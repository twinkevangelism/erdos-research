# Paying for nonprogressions with missing intervals

## Statement

Take a family of distinct subsets of $[n]$ in which each pair of distinct
members meets in a nonempty arithmetic progression (AP). Singletons and
pairs count as APs. Write $e(S)$ for $|S|$ minus the size of its longest
contained AP. The cost of a member is $\min(k,e(S))$ for any positive
integer $k$. The main estimate outside a central strip works even for
the full, untruncated defect $e(S)$.

Choose a nonempty subfamily of ordinary integer intervals in the family.
They have a common integer $c$ by pairwise intersection. Write these
intervals as $[c-x,c+y]$ and let $A,B$ be the greatest left and right
extents respectively. Define

$$
 X=A+1,\quad Y=B+1,\quad w=A+B,\quad
 M=XY-\#\{\text{chosen intervals}\},\quad
 h=\lfloor M/Y\rfloor,\quad r=\lfloor M/X\rfloor.
$$

Here $M$ counts **all** missing cells in the rectangle, including cells
that would correspond to intervals shorter than the minimum member size.
Set $C=[c-h,c+r]$ and

$$
 P=M+hr-\left\lceil\sqrt{4Mhr}\right\rceil,\qquad
 L=n-w-1+h+r .
$$

**Claim for review.** The non-AP members missing $C$ satisfy

$$
 \sum_{S\cap C=\varnothing} e(S) \le PL. \tag{1}
$$

The same bound works if $h,r$ are increased independently up to $A,B$,
provided $hr\le M$. If $(h+1)(r+1)>M$ there are no such members.

Suppose further that for each $z\in C$ some member of size at most $m$
avoids $z$, and the cost of all members through any fixed pair of
distinct sites is at most $W$. Then

$$
 \sum_S\min(k,e(S))\le (h+r+1)mW+PL . \tag{2}
$$

Indeed each member through $z$ meets its chosen avoider, so it can be
charged to a pair consisting of $z$ and a point of that avoider. The
first cut with empty intersection of the non-AP members of size at most
$m$ supplies these avoiders. For $k=1$ the [pair bound](../../pair-degree.md)
gives $W=n-2$. See also the [capped pair estimate](BONUS.md). The cost
of the strip can be replaced by any sharper bound on that subfamily.
No such additional assumptions are needed in (1).

## Proof of (1)

At least one chosen interval has right extent at most $r$. Otherwise the
rectangle would have at least $(r+1)X>M$ missing cells. Likewise some
chosen interval has left extent at most $h$. A nonprogression $S$
missing $C$ meets both intervals. Its nearest points on the two sides of
$c$ therefore have the form $p=c-i$, $q=c+j$ with

$$
 h<i\le A,\qquad r<j\le B .
$$

In particular $p$ and $q$ are consecutive in $S$. Group the members under
consideration by their pair $(i,j)$.

### Counting the groups

Each realized $(i,j)$ leaves the entire rectangle
$0\le x<i$, $0\le y<j$ empty. An interval from that rectangle would
miss the member. Take the union of **all** these missing rectangles.
If there are no groups, (1) holds. Otherwise, after removing the first
$h$ columns and $r$ rows, the union has $u$ cells in $a$ nonempty columns
and $b$ nonempty rows. Each group gives a distinct remaining cell
$(i-1,j-1)$, so there are at most $u$ groups. Restoring the strips gives

$$
 M\ge u+hb+ra+hr\ge u+2\sqrt{hru}+hr
     =(\sqrt{u}+\sqrt{hr})^2 ,
$$

where $ab\ge u$. This proves $u\le P$. A single realized group
requires at least $(h+1)(r+1)$ missing cells.

### Charging one group

Fix a realized $(i,j)$. Among the chosen intervals with $y\ge j$ take
the largest left extent $X_j$. Among those with $x\ge i$ take the
largest right extent $Y_i$. Both maxima exist. The missing cells with
$x>X_j$ and $y\ge j$ are disjoint from the missing rectangle just
described. Thus

$$
 ij+(A-X_j)(Y-j)\le M.
$$

Since $i>M/Y$ and $j<Y$, this gives $A-X_j\le h$.
Switching left and right gives $B-Y_i\le r$.

Within the group, for one member $S$, mark $p,q$, all points of $S$
shared with another member of the group, and all points of $S$ in chosen
intervals covering both $p,q$. Its marked set is an AP of step $q-p$.
In fact every intersection used in this marking is an AP containing
$p,q$ with no intervening term. All those progressions lie on the same
grid and share $p,q$, so their union together with the pair has this
same property. Consequently $e(S)$ is at most the number of unmarked
points of $S$. Such points are disjoint across the group.

Every unmarked point lies outside

$$
 [c-\max(i,X_j),\,c+\max(j,Y_i)] .
$$

There are no points of $S$ strictly between $p,q$. If $X_j>i$, an
interval realizing $X_j$ covers both anchors and the entire extension
to the left. The other side follows likewise. This reasoning also covers
the case where no chosen interval contains both anchors. The group's
total defect is at most

$$
 n-1-\max(i,X_j)-\max(j,Y_i)\le L .
$$

Summing proves (1).

## Capped improvement by residue classes

For (1), the bound $PL$ can be reduced when charging only
$\min(k,e(S))$. Set

$$
 \mathcal B_d=\{(i,j):h<i\le A,\ r<j\le B,\ ij\le M,\ i+j=d\},
 \qquad t_d=\left\lfloor\frac{L+2d-2}{d}\right\rfloor .
$$

Make a list of upper bounds. For each $2\le d\le w$ with nonempty
$\mathcal B_d$, insert $L$ once, followed by $|\mathcal B_d|-1$
copies of

$$
 \min\big(L,\ k(t_d+\lfloor\sqrt L\rfloor)\big).
$$

The sum of the largest $P$ entries (padding with zeros) bounds the
total capped cost outside $C$.

Indeed for each $S$ in a group $(i,j)$, extend its anchors to the
maximal consecutive chain in $S$ in step $d=i+j$. Write $E_S$ for
the points of $S$ off this chain. These points are a subset of the
unmarked points in the per-group proof. Thus the $E_S$ are disjoint
within each group and lie outside $[c-A+h,c+B-r]$, leaving a common
exterior of $L$ sites in at most two intervals. Each residue modulo $d$
has at most $t_d$ exterior sites.

For fixed $d$ distinct groups have different anchor residues because
$1\le i<d$. Take two such groups of sizes $s_1,s_2$. Discard members
of each whose $E_S$ meets the other anchor residue. At most $t_d$
members of each group are discarded. The remaining cross intersections
must all be in the exterior sets on both sides. No two such pairs of
members use the same site, by disjointness within each group. Hence

$$
 (s_1-t_d)_+(s_2-t_d)_+\le L .
$$

At most one group of a given step has more than
$t_d+\lfloor\sqrt L\rfloor$ members. This proves the claimed list bound.

## Sharper estimate using all missing rectangles

Use the **actual** common interval of the chosen unit-step family.
Its extents are $h_0=\min x$ and $r_0=\min y$. Now put

$$
 a=A-h_0,\quad b=B-r_0,\quad X'=a+1,\quad Y'=b+1,\qquad
 M'=X'Y'-(XY-M),\quad D=n-w-1.
$$

Count rows meeting this common interval by $(h_0+r_0+1)mW$.
When $a=0$ or $b=0$ there is no remaining row, since the common interval
is itself a member. Otherwise set $t=1/a+1/b$. We show that the full
defect of the remaining rows is at most

$$
 u(D+tE),\qquad 0\le u,E\le M',
 \qquad u+E\le M'+\lfloor M'/X'\rfloor\lfloor M'/Y'\rfloor . \tag{3}
$$

To see this, translate each interval cell to $(x-h_0,y-r_0)$.
Let $U$ be the union of the southwest rectangles
$[0,i-h_0-1]\times[0,j-r_0-1]$ for all realized nearest pairs outside
the common interval. Let $V$ consist of cells with no chosen interval
cell weakly above and to their right, including equality in each
coordinate. Both sets are missing. Write $u=|U|$, $E=|V|$. Each cell
in their intersection belongs to a completely missing row and a
completely missing column, since the southwest and northeast rectangles
through that cell are both missing. This gives the last bound in (3).

For $1\le s\le b$ let $f_s$ be the number of cells of $U$ in row $s-1$
and $g_s$ the number of cells of $V$ in row $s$. Here a row fixes
the second coordinate. The sequence $f_s$ is nonincreasing and $g_s$
is nondecreasing. At most $f_s$ groups have $j=r_0+s$, and for each
the left deficit $A-X_j$ equals $g_s$. Hence by the reversed Chebyshev
sum inequality their total left deficit is at most

$$
 \sum_{s=1}^b f_sg_s
 \le \frac{(\sum_s f_s)(\sum_s g_s)}{b}\le uE/b .
$$

The reversed inequality follows also by summing
$(f_s-f_t)(g_s-g_t)\le0$ over ordered indices. The other side contributes
at most $uE/a$. The per-group argument above requires only that the
nearest anchors exist within the two extents, which holds for the actual
core. Its cost is at most $D$ plus these two deficits. This proves (3).

A useful corollary when few cells are missing is

$$
 4M'<X'Y',\qquad
 D\big(1-4M'/(X'Y')\big)\ge tM'
 \quad\Longrightarrow\quad
 \sum_{S\text{ missing the actual core}}e(S)\le M'D . \tag{4}
$$

Indeed, for each $(x,y)$ in $U\cap V$ we have
$(x+1)(y+1)\le M'<X'Y'/4$. If $x+1\le X'/2$, its row has at least
$X'/2$ cells in $V$, while the overlap on this row is at most
$M'/Y'$ by the number of empty columns. Sum this estimate over all
such rows. Apply the analogous argument to columns when $y+1\le Y'/2$.
Thus $|U\cap V|\le 4M'E/(X'Y')$, so
$E(1-4M'/(X'Y'))\le M'-u$. The hypotheses of (4) yield
$u(D+tE)\le uD+(M'-u)D=M'D$.

For a simple bound with **no** unknown core extents, use the original
$h,r$ from the statement. Suppose $A,B\ge1$ and

$$
 4M<XY,\qquad
 D(1-4M/(XY))\ge M(1/A+1/B),\qquad
 D\min(Y-r,X-h)\ge mW .
$$

Then the entire family costs at most

$$
 mW+MD. \tag{5}
$$

In fact $M'/(X'Y')\le M/(XY)$ because the number of chosen intervals
stays fixed. Also $M'\le M-h_0Y$ and $M\le AY$, so $M'/a\le M/A$
when $a>0$, and likewise for $b$. Thus (4) applies unless the exterior
classes are already empty. Finally
$M-M'=h_0(Y-r_0)+r_0 X\ge(h_0+r_0)\min(Y-r,X-h)$, paying the extra
points of the actual core.

## Linear price for use with other bounds

Here $K$ denotes the number of chosen intervals, $T=\lfloor(w+2)^2/4\rfloor$
the balanced **full** area, and $P_0$ an independent upper bound on the
total capped defect. Let $R$ be an upper bound on the capped cost of rows
through any one site, such as $mW$. For $P_0>R$ and a positive integer
$\lambda$, put

$$
 H=\lceil(P_0-R)/\lambda\rceil,\qquad
 l=\lfloor(w+2)/2\rfloor-\lceil\sqrt H\rceil.
$$

If $l\ge2$, $H\le l(l-1)$ and $\lambda(l-\lfloor H/l\rfloor)\ge R$,
the following additional test suffices to obtain (6) below. Either

- $\lambda\ge D+2H/(l-1)$, or
- $4H<l^2$, $\lambda\ge D$ and $D(1-4H/l^2)\ge 2H/(l-1)$.

Then

$$
 \sum_S\min(k,e(S))+\lambda K\le R+\lambda T . \tag{6}
$$

For $T-K\ge H$ this follows from $P_0$. Otherwise $M\le T-K<H$.
Also $T-XY\le T-K$, so $\min(X,Y)\ge l$ by completing the square.
Consequently $M'/a\le M/A\le H/(l-1)$ and the same bound holds on
the other side when both extents are positive. As above, the case of a
zero reduced extent has no exterior cost. The first test gives exterior
cost at most $\lambda M'$ by (3), dropping the constraint on $u+E$.
The second test gives it by (4). Since
$M-M'\ge(h_0+r_0)(l-\lfloor H/l\rfloor)$, the remaining allowance
$\lambda(M-M')$ pays the extra core sites, proving (6).
When $P_0\le R$, (6) is immediate with slope zero.

The function `slope(n, w, p0, root)` returns a valid integer slope for
this test, with $P_0$ and $R$ given by the last two arguments. It may also
use the trivial slope $P_0-R$ when $T-K\ge1$ covers every family except
the full balanced rectangle. In that exceptional case $M=0$, so (2)
gives the single-site price. The routine presumes a nonempty chosen
interval family and a nonnegative integer $w<n$.

## Direct control

Run `python -OB interval_pin.py` in this directory. The script tests (1)
on actual subsets for orders 1 through 7. It enumerates each pivot and
every nonempty collection of intervals of length at least two containing
it. For each eligible nearest pair it maximizes total defect over all
compatible non-AP subfamilies by a small exhaustive recursion. It checks
the stronger group bound and adds the individual maxima, even though
choices in different groups can conflict. The check is independent of
the auxiliary pair estimate used only in (2). It is a finite sanity
check of the written argument. It also checks the area estimate (3) and
the implication (4) using explicitly formed southwest and northeast
cell sets. For the residue list it compares the compressed arithmetic
with direct enumeration at four larger rectangles and caps 1 through 8.
It also tests the unit cap on the small instances. The small test does
not replace the proof requiring compatibility across groups.
On Python 3.12.16 one thread completed the deterministic test
through 7 in 0.845 seconds. It examined 75,561 pivot and interval
collections. Of these, 437 had positive exterior defect with the original
strip, across 465 eligible groups. With the actual core 20,392 had
positive exterior defect. No subrange timed out. The control does not
establish the general conjecture.
