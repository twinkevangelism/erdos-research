# An interval density test at 100

This is a written sufficient condition for the first-cut branch of [BRIDGE.md](BRIDGE.md). The argument uses the [non-AP pair-degree theorem](../../pair-degree.md) and the nearest-pair principle in [INTERVAL_PIN.md](INTERVAL_PIN.md). No optimizer or randomized step is involved.

Let $\mathcal F$ consist of distinct subsets of $[100]$. Intersections of distinct members must be nonempty arithmetic progressions (APs), including singletons and pairs. Suppose that **every point is missed by some member of size at most eight**. In the first-cut branch the non-AP members of size at most $m\le8$ supply these witnesses. There are no singleton members.

Let $I$ be the number of step-one AP members, including adjacent pairs. If $I>0$, write $W$ for the size of their union, $w=W-1$, and $D=100-W$.

**Claim.** If $I>\lfloor W^2/4\rfloor$, then $|\mathcal F|\le4912<4975=B(100)$. Thus this range is excluded at once for every $m\le8$ and every possible shortest size $v$. The claim only addresses dense interval families.

## Counting APs

There are at most eight pair members. An intersecting family of pairs is a star or is contained in a triangle, and the leaves of a star all belong to an avoider of its center.

There are at most 24 three-term AP members. Each fixed pair lies in at most three such APs by choosing its two positions. If there is a common point, its avoider of size at most eight supplies at most eight pairs. Otherwise fix any two distinct three-term AP members $T,U$ and put $j=|T\cap U|\in\{1,2\}$. Each triple that hits the common part can be charged to some shared point $x$ and a point of a fixed three-term AP member avoiding $x$. Every remaining triple hits both differences. This needs at most $3j+(3-j)^2=7$ pairs, giving at most 21 triples in this case.

For step $d$, all active APs lie on one residue line and have a common point by the interval property on that line. Write $t=\lfloor99/d\rfloor$. For $t\ge4$ the number of APs of length at least four is at most
$$
 Q_4(t)=\lfloor(t+2)^2/4\rfloor-6.
$$
This is attained among the candidate intervals through a middle site by deleting the six cells of length at most three. For $t=3$ use $Q_4(3)=1$, and for $t<3$ use zero. Balancing follows either from [APFAST.md](APFAST.md) or by subtracting from all intervals of length at least four the counts strictly on each side of the common point. These side counts are convex functions of their lengths, so their sum is minimized at a balanced split.

For clarity, the complete table of $Q_4(\lfloor99/d\rfloor)$ follows.

| $d$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10–11 | 12 | 13–14 | 15–16 | 17–19 | 20–24 | 25–33 | $\ge34$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| per step | 2544 | 644 | 300 | 163 | 104 | 75 | 58 | 43 | 36 | 24 | 19 | 14 | 10 | 6 | 3 | 1 | 0 |

The sum over $d\ge2$ is 1580. Thus the AP count is at most $1612+Q_4(W-1)$, where only the first step uses the actual union size.

## Why the holes limit the non-AP count

Fix a common site $c$ of the intervals and denote their maximum left and right extents by $A,B$. Put $X=A+1$, $Y=B+1$. Then $X+Y=W+1$. Let $M=XY-I$ be the actual number of missing cells, including all excluded short cells. The density hypothesis implies
$$
 M<\min(X,Y)
$$
since $XY-\min(X,Y)$ is the product of two nonnegative integers of sum $W$, hence at most $\lfloor W^2/4\rfloor$.

There are at most $8\cdot98-\binom82=756$ non-AP members containing $c$. Indeed each must meet one chosen avoider of $c$ of size at most eight. Order the sites of that avoider. For the $t$-th hit class, $t$ starting at zero, delete the $t$ earlier sites and apply the pair-degree theorem through $c$ and the chosen hit. This gives at most $98-t$ non-AP members.

Both intervals ending and intervals beginning at $c$ must be present, since omitting a whole row or column costs at least $\min(X,Y)$ cells. Any member avoiding $c$ therefore has nearest sites $p=c-i$ and $q=c+j$ on the two sides, with $1\le i\le A$ and $1\le j\le B$. The entire southwest rectangle of cells $(x,y)$ with $0\le x<i$, $0\le y<j$ is missing. In particular every realized pair $(i,j)$ uses its own distinct missing cell $(i-1,j-1)$.

For a fixed realized pair, an interval covering $p,q$ and reaching the left endpoint of the union must exist. Otherwise all $Y-j$ cells with $x=A,y\ge j$ would also be missing, giving $M\ge ij+Y-j\ge Y$. Likewise some interval covers $p,q$ and reaches the right endpoint. The trace of every member of this group on the union of intervals is therefore an AP of step $i+j$. Indeed its intersections with these two extreme intervals are APs sharing the consecutive sites $p,q$. They have the same step, and their union is the full trace.

In each member the same AP can be extended to include **every point shared with any other member of the group**, since all these intersections contain the same consecutive sites. A non-AP member must have at least one further site. This site is outside the union of intervals and private within the group. Each group thus has at most $D$ non-AP members, so there are at most $756+MD$ non-AP members in all.

## Combining the two estimates

Write $T=\lfloor(W+1)^2/4\rfloor$. For $W\ge5$ we have $Q_4(W-1)=T-6$. Since $M<\min(X,Y)$ is integral, $M\le (W-1)/2$. Therefore
$$
 T+MD\le (W+1)^2/4+(100-W)(W-1)/2\le 101^2/4 .
$$
The last difference is $(100-W)(104-W)/4$. The left side is integral, hence at most 2550. Adding the bounds gives $1612-6+756+2550=4912$. For $W\le4$ use $Q_4(W-1)\le1$ and $M\le1$ directly.

For the variables of [BRIDGE.md](BRIDGE.md) the test is simply
$$
 Q(w,v_-)-H>\lfloor(w+1)^2/4\rfloor.
$$
One can use the actual value of $v$ or the same lower endpoint $v_-$ that defines $H$.

## Additional refinements for review

For $k\le8$ in place of eight, replace 756 by $98k-\binom{k}{2}$ and 24 by $\max(21,3k)$, and use $\max(3,k)$ instead of eight pairs. If $v$ excludes pairs or triples their respective contributions vanish.

In the dense regime fix an avoider of $c$ of size at most $k$ with anchors $p,q$ as above. Write $\kappa(g)$ for the maximum size of a divisibility antichain among the divisors of $g$. By [INTERIOR_PAIR.md](INTERIOR_PAIR.md), the first two hit classes through $c,p$ and $c,q$ have at most $D\kappa(i)$ and $D\kappa(j)$ non-AP members. The full union is available for both pairs by the extreme intervals covering $p,q$. Thus for $k\ge2$ the count of non-AP members through $c$ may be further bounded by
$$
 D(\kappa(i)+\kappa(j))+96(k-2)-\binom{k-2}{2}.
$$
For an estimate independent of the anchors maximize over $ij\le M$. One may use $\kappa(g)\le\tau(g)-\Omega(g)$ by removing a chain of length $1+\Omega(g)$.

A step-$d$ AP avoiding $c$ must have $d=i'+j'$ for its own pair of nearest anchors. Each integer span $v-1$ through $d-2$ appears at least once in its missing southwest rectangle. There are therefore at least $\max(0,d-v)$ missing admissible cells, forcing $d\le v+H$ when $H$ uses the actual $v$. In particular all AP members of steps larger than $v+H$ pass through $c$. Such a step divisible by the step of any AP member avoiding $c$ is impossible, by incompatible residues. For the chosen small avoider with trace of step $s=i+j$, every AP through $c$ of step $d$ with $\gcd(d,s)\nmid i$ must reach outside the interval union to meet the avoider.

## Corollary for short minimum members

In the first-cut notation the same estimates prove the desired bound for all $(m,2)$ with $3\le m\le5$ and for $(4,3)$ at order 100. The two-point cases also follow from [TWO100.md](TWO100.md) when its hypotheses hold.

For the cases here one may assume $I\le2500$, since the density test handles all larger values. Set $I=0$ when there are no unit intervals. In bounding $|\mathcal F|$ it suffices to add $I$, 1580 for all nonunit APs of length at least four, an allowance for three-term APs and pairs, and the non-AP count. The double counting of some unit intervals can only increase the bound.

For $v=2$ let $V$ be a pair member. Choose any avoider of one endpoint of size at most five. It contains the other endpoint. At most $5\cdot98-10=480$ non-AP members contain that other endpoint. Each non-AP member missing it contains the first endpoint and hits one of the at most four remaining avoider sites. Delete the forbidden endpoint before ordering these partners to obtain at most $4\cdot97-6=382$ additional members. The resulting total is at most
$$
 2500+1580+21+5+480+382=4968.
$$

Now suppose $m=4,v=3$. Take a shortest member $V$ and a witness $U$ of size at most four avoiding one point of $V$. Put $J=V\cap U$, $j=|J|\in\{1,2\}$. As in [BRIDGE.md](BRIDGE.md), first count non-AP members hitting $J$ by ordering its sites, taking a separate avoider of size at most four for each first hit, and ordering its remaining partners. Then count members missing $J$ by ordering the two differences $V\setminus J,U\setminus J$. With $R(q)=98q-\binom q2$, this costs at most

$$
 jR(4)-4\binom j2+(3-j)R(4-j)-
 (4-j)\left(j(3-j)+\binom{3-j}2\right)=959
$$

for either $j$. If $|\mathcal F|\ge4976$, it follows that $I\ge4976-959-1580-21=2416$. This implies $W\ge98$, since a union with 97 sites holds at most $49^2$ candidates. Both $X,Y\ge39$ since $38\cdot63<2416$ and $X+Y\le101$. For $W=100,99,98$, the respective upper bounds on $M$ are $134,84,34$.

Every member hits $[c-11,c+11]$ because the $12^2$ cells with both extents at most 11 cannot all be missing. Call these sites central. For any two distinct central sites $x,y$, at least 28 choices on each side are available in the rectangle of candidate intervals containing them both. The smaller rectangle has dimensions $a,b\ge28$. Its $ab$ cells cannot all be missing. Let $\ell,r$ be the numbers of union sites at either end lost when restricting to intervals containing $x,y$. The retained cells lie in an $(a-\ell)$ by $(b-r)$ rectangle. Therefore
$$
  M\ge b\ell+ar-\ell r\ge28t-t^2/4,\qquad t=\ell+r.
$$
Each loss separately is at most $\lfloor M/28\rfloor\le4$. On $0\le t\le8$ the quadratic is increasing, and the three bounds on $M$ give $t\le5,3,1$ respectively. Hence $D+t\le5$.

The divisor width of every gap $g\le22$ is at most two. A prime power gives width one, and any other such gap larger than one has the form $p^a q$ for distinct primes. Its divisors are a union of two chains. Thus [INTERIOR_PAIR.md](INTERIOR_PAIR.md) bounds the number of non-AP members through $x,y$ by $2(D+t)\le10$.

If $J$ contains a central site, order it first and order a central site of its avoider first. Otherwise both differences have central sites, and order them first in their respective groups. Either choice gives a central pair of distinct sites in a bucket previously allowed at least $98-j\ge96$ members. This saves at least 86. Consequently
$$
 |\mathcal F|\le2500+1580+21+959-86=4974,
$$
a contradiction.


## Optional simultaneous pair and AP count

This refinement is independent of the preceding numerical corollaries. Fix $x<y$ of gap $g$. Consider any bucket of $h$ non-AP members through $x,y$. For each positive divisor $d$ of $g$, let $P_d$ be the union of **all** step-$d$ AP members through this pair. If it is nonempty write $u=g/d$ and $p=|P_d|$.

Include these AP members when determining private points in the bucket. Each non-AP having a private point can use a distinct site outside $P_d$. The remaining non-APs have every point shared with some other bucket member or an included AP. Apply the label argument in [pair-degree.md](../../pair-degree.md) to those remaining rows. The consequence is
$$
 p\le100-h+2e(g),
$$
where $e(g)$ is the number of edges in the divisor lattice of $g$, meaning all $q\to pq$ where $p$ is prime and $pq$ divides $g$. Indeed a missing central grid label requires at least two edges into an unoccupied divisor. Each exterior label uses one edge into an occupied divisor and a choice of side. Labels are distinct, so at most $2e(g)$ such rows are possible.

A sharper version uses the downset $D$ of all occupied central grids in the wholly shared non-APs and the included APs. Write $I(D),b(D),t_q(D)$ as in [BONUS.md](BONUS.md). The divisor $u$ belongs to $D$. Among $I(D)$ occupied central sites, only $u+1$ belong to $P_d$. The others are unavailable as private sites since every site in a wholly shared row or an included AP is unavailable. Thus one may use
$$
 p\le100-h+
 \max_{D\ni u}\left(b(D)+2\sum_q t_q(D)-I(D)+u+1\right).
$$

For a minimum AP size $k$, let $F(i,j)$ count pairs $0\le a\le i$, $0\le b\le j$ with $a+b+u+1\ge k$. Take $A=\lfloor(x-1)/d\rfloor$, $B=\lfloor(100-y)/d\rfloor$. The extreme extensions $i,j$ of the step-$d$ members satisfy $i\le A$, $j\le B$ and $i+j+u+1=p$, since the intervals on that residue line all contain the anchor pair. The ratio $F(i,j)/(i+j+1)$ is nondecreasing in each coordinate. A new column adds at least the previous average per column, which is at least this ratio, and a new row has the corresponding property. Consequently the number of such step-$d$ APs through the pair is at most
$$
 F(A,B)\min\left(1,\frac{\max(0,p_*-u)}{A+B+1}\right),
$$
where $p_*$ is any of the displayed upper bounds on $p$. The estimate also covers absence of such APs. When maximizing a nonnegative weighted sum of these bounds and $h$, the resulting function is piecewise linear in $h$. Checking the endpoints of the allowed range of $h$ and the breakpoints inside it suffices if the terms are left unrounded until the end.
