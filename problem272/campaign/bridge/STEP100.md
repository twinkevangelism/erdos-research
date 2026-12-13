# Order 100 via simultaneous pair and progression counts

## Claim for review

Use the hypotheses and notation of [BRIDGE.md](BRIDGE.md) at $N=100$. Distinct subsets of $[100]$ meet pairwise in a nonempty arithmetic progression (AP), with one and two points allowed. Let $m$ be the first size at which the non-AP members of size at most $m$ have no common point. Let $v$ be the minimum size of any member. The bound

$$
|\mathcal F|\le 4975=1+\binom{100}{2}+\lfloor 99/4\rfloor
$$

holds for $(m,v)=(4,3),(4,4),(6,2)$ by the argument and integer weights below. No assertion about other orders or the complementary branch is needed here.

## Pay for APs and non-APs using the same pair

Write $I$ for the number of step-one AP members and $M=2550-I$. These intervals pairwise intersect and have a common point, so $I\le 50\cdot51$. Let $k=\max(3,v)$. APs of step at least two with fewer than $k$ terms can only be pairs, and only if $v=2$. In that case the number of all pair members is at most $m$. Indeed a pairwise intersecting graph is contained in a star or triangle. For a star centered at $c$, a non-AP of size at most $m$ missing $c$ contains all the leaves. We can safely overcount pair members already counted at step one.

For $2\le d\le\lfloor99/(k-1)\rfloor$, let $A_d$ count step-$d$ members of size at least $k$. They lie on one residue line and have a common point by interval intersection. Writing $r=\lfloor99/d\rfloor$, an upper bound is
$$
 Q_d=\max_{0\le c\le r}\sum_{i=0}^c
       [r-c+1-\max(0,k-1-i)]_+ .
$$
Here the line can be padded to $r+1$ sites, with the pivot at index $c$ and left extent $i$. Also the number of candidate such APs through $x<y$ is zero unless $d\mid y-x$, and otherwise equals
$$
 C_d(x,y)=\sum_{i=0}^{\lfloor(x-1)/d\rfloor}
 [\lfloor(100-y)/d\rfloor+1-\max(0,k-1-(y-x)/d-i)]_+.
$$
This time $i$ counts steps from the start to $x$.

Partition the family into buckets, each containing rows through a fixed unordered pair. A weight $p_d\in[0,1000]$ lets us pay $1000-p_d$ units per step-$d$ AP from the global count and $p_d$ units from the corresponding bucket. For $L\le M\le H$, the cost outside the buckets is at most
$$
 1000(2550-L+m\,{\bf1}_{v=2})+\sum_d (1000-p_d)Q_d .
$$
The cost of a bucket with anchors $x,y$ is at most
$$
 1000 B(x,y)+\sum_d p_d C_d(x,y)
$$
when $B$ bounds its number of non-APs. Take the maximum of this **combined** cost over anchor pairs for each bucket. The global plus all bucket costs, divided by 1000 and rounded down, bound the family size. In this way a pair with a high AP count can be inexpensive for non-APs.

## A bound for the non-APs through each pair

For the small-$M$ intervals in the checker, $M\le H\le440$. Let $c$ be a common point of the $I$ unit intervals. In the full endpoint rectangle of size $c(101-c)$ at most $H$ cells are missing, including the singleton cell. Since $c(101-c)\ge2550-H$, each side has at least
$$
 h_0=\left\lceil(101-\sqrt{1+4H})/2\right\rceil
$$
choices of endpoint. For $x<y$, sort $\min(x,h_0)$ and $\min(101-y,h_0)$ into $a\le b$. If $ab\le H$ use the [pair-degree bound](../../pair-degree.md) of 98.

Otherwise, among the actual numbers $a'=\min(x,c)$ of left endpoint choices and $b'=\min(101-y,101-c)$ of right endpoint choices for intervals containing both anchors, $a'b'>H$. There is at least one such interval. Their union $J$ omits $\ell$ and $r$ sites at the two ends of $[100]$. Then
$$
 b'\ell+a'r-\ell r\le H .
$$
In particular $\ell\le H/b'$ and $r\le H/a'$. We may reduce $a',b'$ to their respective lower bounds, then reflect if necessary so the smaller lower bound is $a$ on the left. Both losses remain below their respective reduced numbers of choices since $ab>H$. Consequently
$$
 \ell+r\le t=
 \begin{cases}
 \lfloor H/a\rfloor,&H\le a(b-a),\\
 a+b-\lceil2\sqrt{ab-H}\rceil,&H>a(b-a).
 \end{cases}
$$
In the first case $r\le H/a\le b-a$, so $b\ell+ar-\ell r\ge a(\ell+r)$. In the second use $(a-\ell)(b-r)\ge ab-H$ and the arithmetic-geometric mean inequality. The bound on the **sum** holds in the original orientation.

Apply the capped estimate of [INTERIOR_PAIR.md](INTERIOR_PAIR.md) with cap one and union $J$. Its basic cost is at most $t$. For each divisor $h>1$ of $g=y-x$ and each side it adds at most the number of divisors of $h$ with at least two distinct prime factors. This equals $\tau(h)-1-\Omega(h)$ by counting prime powers. Only pay for a side that could contain a site outside $J$ congruent to $x$ modulo $h$. On the left this requires $h<x$ and $(x-1)\bmod h<t$, since the earliest positive such site is $1+((x-1)\bmod h)$ and it must be below $x$. On the right reflection gives $h\le100-y$ and $(100-y)\bmod h<t$. Use the minimum of the result and 98. Call this bound $B_3(x,y)$.

## Extra saving when non-AP members in a bucket have size at least four

Let $\mathcal B$ be the non-AP rows in this bucket. For any third site $z$ shared by two such rows, their AP intersection contains the shortest AP spanning $x,y,z$. Normalize $x,y$ to $0,1$. If $z$ has reduced denominator $q>1$, then $q\mid g$ and these two rows contain the central grid $\{0,1/p,\ldots,1\}$ for a prime $p\mid q$. If $q=1$, then $z$ lies strictly outside $[0,1]$ in these coordinates, so both rows contain $-1$ or $2$.

Let $T$ be a union bound for rows having at least one of the following patterns.

* For each prime $p\mid g$, take the minimum $B_3$ on adjacent pairs of the central $p$-grid.
* For each feasible extension $x-g$ or $y+g$, take the minimum $B_3$ on the three pairs of the triple formed with $x,y$.

Sum these bounds. Every row that contains none of the patterns has at least two sites besides $x,y$, all private to that row in $\mathcal B$. If there are $j$ such rows, deleting these sites leaves at most $98-2j$ other non-AP rows by the pair-degree theorem on the reduced ground. Therefore $|\mathcal B|\le98-j$ and $|\mathcal B|\le T+j$. Thus the bound in this case is
$$
 B_4(x,y)=\min(B_3(x,y),\lfloor(98+T)/2\rfloor).
$$
Independently, if $i$ other distinct sites are forbidden in a bucket then replace either bound by its minimum with $98-i$.

## The buckets and the computation

For $v\ge3$ take a shortest member $V$, fix $z\in V$ and take a non-AP $W$ of size at most $m$ avoiding $z$. Write $j=|V\cap W|$, with $1\le j<v$. Order $V$, putting $V\cap W$ first. A row is assigned to its first hit of $V$ at index $i$ starting at zero. If $i<j$, take as partners the points of a non-AP of size at most $m$ missing that hit. Otherwise take $W\setminus V$, with at most $m-j$ points. Remove earlier forbidden sites from the partner list and assign by the earliest partner, say at index $s$. Such a partner exists by pairwise intersection, including when a witness is itself the row. At least $i+s$ distinct sites are excluded. Summing bucket maxima over the indicated upper lengths is safe as costs are nonnegative. Maximize over $j$, using $B_4$ when $v=4$ and $B_3$ when $v=3$.

For $V=\{x,y\}$ first assign all rows through $x$ to at most $m$ partners via an avoider of $x$. Rows missing $x$ meet $y$ and have at most $m-1$ other partners via an avoider of $y$ containing $x$. If any non-AP triple misses either endpoint, orient $V$ so that it misses $y$. Use it as the avoider of $y$. This needs just $m+2$ buckets using $B_3$. If none does, all non-AP triples contain $x$, so the second group of at most $m-1$ buckets may use $B_4$. The checker uses the larger of the two totals and ignores ordering discounts here. For the unweighted tail one can always use the general two-star partition with the ordering discounts.

Run **python -B step100.py**. The first four entries in each archive line are $m,v,L,H$. The remaining entries give the step weights with default 1000. A small dual linear program suggested weights, but the replay uses only standard-library integer calculations. For larger $M$, take the global AP bounds in full, use the $98-i-s$ non-AP cap for each ordered bucket and the same bound on the unit intervals. This tail suffices from $M=217,396,312$ for $(4,3),(4,4),(6,2)$ respectively. The archive covers every lower integer. The test is an exact bound on this branch, conditional on the written inequalities. It uses no earlier numerical cutoff.
