# An explicit eventual bound without a common point

**Theorem for review.** For $n\ge500000$, the maximum size of a family
of distinct subsets of $[n]$ with empty total intersection and nonempty
arithmetic progression (AP) intersections between distinct members is
$$
 H=1+\binom n2 .
$$
Singletons and pairs count as APs. The lower bound uses all pairs and
triples through 1 together with $[2,n]$. Members through 1 meet each
other in one or two points, and meet the extra member in one or two
points. Their common point is excluded by that member.

[Earlier work](SOURCES.md) includes an [eventual nonstarred result
by Nistal and Codex](https://github.com/n1stal/conjecture-lab/blob/671d13d3546fe1f8abde018ade81b74f11adc7cd/research/erdos272-eventual/STATEMENTS.md).
Li Xiang's [development branch at de04714](https://github.com/lixiang90/Erdos272/blob/de04714a610a2659b2015465907bfaa8183eb8e8/formal/PublicResults.lean)
states the unrestricted formula $H+\lfloor(n-1)/4\rfloor$ from 2300
onward. These are different conclusions. Neither external proof is an
input here, and we have not rebuilt them. We give an explicit argument
using the local [quadratic exception bound](QUADRATIC.md) and a refinement
of [the large-member count](large-nonap.md). No priority claim is intended.

## Forcing a point common to the short non-APs

Suppose $|F|>H$. Let $D$ denote the non-AP members.
The AP bound preceding (2) in [QUADRATIC.md](QUADRATIC.md) gives
$
 |D|/n^2>1/2-1/(2n)-0.41125-15/500000\ge0.088719>0.088 .
$

All members of $D$ of size at most 209 must share a point if there
are any. Otherwise choose one such $A$ and, for each $x\in A$, one
such $B_x$ missing $x$. Every member of $D$ contains some
$x\in A$ and some $y\in B_x$, with $x\ne y$. The
[pair-degree theorem](pair-degree.md) gives
$|D|\le209^2(n-2)<0.088n^2$, a contradiction.

We next show that fewer than $0.0828n^2$ members of $D$ have size
at least 210. For each of these members $A$, choose a longest AP
$I_A\subset A$ and put $E_A=A\setminus I_A$. We have $|E_A|\ge1$.

## At least 39 points outside the progression

Restrict attention to these members, and fix two points $x,y$ of
distance $\delta$. For a member containing them, its shared part
consists of the pair together with the other points occurring in
another such member through the pair. If this part is an AP then at
least 39 points are private, so there are at most $(n-2)/39$ such
members. Otherwise use the [shared-part labels](large-nonap.md)
from the pair-degree argument. There are at most
$$
 \tau(\delta)(1+2\log_2 n)
$$
members of this second kind, with $\tau$ the divisor count.
Indeed a central label divides $\delta$, and an extension label is
a divisor of $\delta$, a prime factor of that divisor and a sign.
The divisibility follows since a grid of denominator $j$ through
the two points requires $j\mid\delta$, and the least common
multiple of the grid denominators still divides $\delta$. Labels within each kind are distinct.
The shared-part argument applies even if the original member also
has private points, since every grid forced by two members is shared.

For fixed $x$, summing $\tau(|x-y|)$ over $y\ne x$ gives at most
$(n-1)(1+\log n)$, by summing $\lfloor m/d\rfloor$ on each side
of length $m$. Let $r\ge210$ be the smallest size in this class,
omitting the estimate if the class is empty. The degree at each $x$
is bounded by the summed pair degrees divided by $r-1$. Every member
meets a fixed smallest one, so the class has size at most
$$
 \frac{210}{209}n^2
 \left(\frac1{39}+
 \frac{(1+2\log_2 n)(1+\log n)}{n}\right)
 <0.0269 n^2 .
$$
The correction decreases in this range. At 500000 use
$\log_2 n<19$ and $\log n<13.2$.

## Between 1 and 38 points outside the progression

Group by the step $d$ of $I_A$ and by
$$
 h\le |I_A|<(22/5)h,\qquad h=171(22/5)^i,\quad i=0,1,\ldots .
$$
These groups cover all remaining large members since $|I_A|\ge172$.
Fix a nonempty group. Let $w=\lceil n/d\rceil$ and
$$
 j=\min\left(7,\left\lfloor\frac{w-39}{h-39}\right\rfloor\right).
$$

For fixed $z$ outside the progression, consider all $I_A$ with
$z\in E_A$. Two of them overlap in at most 39 terms. Indeed if
they share at least two terms, the step of $A\cap B$ divides $d$
since the overlap includes two consecutive terms of the grid.
Step $d$ would extend $I_A$ to $z$ inside $A$, impossible by
maximality. A smaller step forces at least one exterior term in
each gap of the overlap, giving at most $38+1$ shared terms of
the two progressions.

In grid units, starts in one residue class are therefore separated
by at least $h-39$. Removing the last 39 terms of each progression
gives disjoint prefixes, so there are at most $n/(h-39)$ across
all residues. A residue containing $u$ starts needs at least
$u(h-39)+39$ positions. When $j<7$ it contains at most $j$ starts.
For any $j$ there are at most two progressions containing a fixed
point, since with three intervals through one point,
the first and second would both cover the segment from the second
start to the third, containing at least $h-39>39$ terms.

Choose $A_0$ in the group minimizing $e_0=|E_{A_0}|$. Write
$I_0=I_{A_0}$ and $E_0=E_{A_0}$. Every member meets $A_0$. Bound
the group by adding the following three counts, allowing overlap.

1. If $I_A$ meets $I_0$, choose any $z\in E_A$. At fixed $z$ the
   progressions meeting $I_0$ lie in its residue class. At most one
   starts before the left endpoint of $I_0$ minus 39, since two such
   intervals would already overlap in more than 39 terms. The other
   starts occupy a range of length at most $(22/5)h+39$, which is
   strictly less than $6(h-39)$ for $h\ge171$. Thus there are at most
   seven, and at most $j$ using the residue bound. This costs $jn$.
2. If $I_A$ meets $E_0$, count all pairs of a hit in $E_0$ and a
   point $z\in E_A$. At each fixed pair there are at most $\min(2,j)$
   possibilities. Each member supplies at least $e_0$ pairs. This costs
   $\min(2,j)n$.
3. If $E_A$ meets $A_0$, sum the prefix bound over the exterior
   hit in $A_0$. This costs at most
   $((22/5)h+38)n/(h-39)<6n$.
   For $j<7$ it also costs at most $jd(w+38)\le j(n+39d)$ by
   summing the residue bound, since $|I_0|\le w$.

For $1\le k\le7$, the condition $j\ge k$ implies
$$
 d\le \frac{n}{k(h-39)+38}
 \le \frac{n(5/22)^i}{132k+38}.
$$
Indeed $w\ge k(h-39)+39$ and $w<n/d+1$. The last inequality uses
$38-39k<0$. Substituting $k=j$ in the third count, the group size
is at most $C_j n$, where the following entries round up.

| $j$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $C_j$ | 0 | 3.23 | 6.26 | 8.27 | 10.28 | 12.28 | 14 | 15 |

Sum the increments over the steps admitting each $k$ and then over
the geometric sequence of $h$. The total is at most
$$
 n^2\frac{22}{17}\sum_{k=1}^7\frac{C_k-C_{k-1}}{132k+38}
 <0.0559 n^2 .
$$
Together the two classes give the required strict bound.

## Recovering the exception hypothesis

There are now more than $0.0052n^2$ short non-APs, sharing a point
$c$. Write $D_c$ for all non-APs through $c$ and $T=|D|-|D_c|$.
Whenever $|D_c|>a n^2$, each avoider of $c$ has size greater than
$an$, as it must meet every member of $D_c$ and each pair through
$c$ belongs to at most $n-2$ non-APs. Summing the pair-degree bound
over all ordered pairs of distinct points gives
$$
 T(an)(an-1)\le n(n-1)(n-2),\qquad
 \frac{T}{n^2}<\frac1{a(an-1)} .
$$
At $n\ge500000$, starting at $a=0.0052$, the new lower bound
$0.088-1/(a(an-1))$ on $|D_c|/n^2$ successively exceeds $0.0139$
and $0.077$. At $a=0.077$ the displayed bound on $T/n^2$ is below
$1/250$. This contradicts the [quadratic exception theorem](QUADRATIC.md).

The final constants, including the seven rounded costs and the
three substitutions, are checked by **eventual** in
[check_quadratic.py](check_quadratic.py). Run that check and the
prerequisites in [QUADRATIC.md](QUADRATIC.md). The structural steps
are written proofs for review. This argument leaves smaller orders
open outside the cases already covered and has not been formalized in Lean.
