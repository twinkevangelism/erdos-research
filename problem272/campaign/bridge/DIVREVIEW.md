# Short progression counts and a pair inside the interval family

For review, the estimates below give $|\mathcal F|\le4975$ at order
100 when $(m,v)$ is $(4,2)$, $(5,2)$ or $(4,3)$ in the notation of
[BRIDGE.md](BRIDGE.md). The arguments for $v=2$ also work with any
two-point transversal when $m\le5$. The only project inputs apart
from elementary counting are [the fixed-pair theorem](../../pair-degree.md)
and [the interval pair bound](INTERIOR_PAIR.md).

## Witness pairs

Let $V$ be a transversal with $v$ points, $v\in\{2,3\}$.
Every point is missed by some non-AP member of size at most $m$.
Take such a member $W$ avoiding a specified point of $V$.
Write $J=V\cap W$ and $j=|J|$, so $1\le j<v$.
Every member has a pair from the following list.

* For each $x\in J$, choose a non-AP member $W_x$ of size at most
  $m$ missing $x$. List the pairs of $x$ with points of $W_x$.
* Also list all pairs joining $V\setminus J$ to $W\setminus J$.

A member hitting $J$ uses the first rule and a member missing $J$ uses
the second. The number of pairs is at most
$P=jm+(v-j)(m-j)$. An AP with $\ell$ points containing a fixed pair
is determined by their ordered positions on that AP, giving at most
$\binom\ell2$ such progressions. In fact if the gap is $g$, the bound
is $\sum_{a\mid g,\ a<\ell}(\ell-a)$, since their position difference
$a$ must divide $g$.

Let $D$ count non-AP members. With $R(q)=98q-\binom q2$ the ordered
witness bound of BRIDGE, using only the pair bound, gives
$$
 D\le jR(m)-m\binom j2+
 (v-j)R(m-j)-(m-j)\left(j(v-j)+\binom{v-j}2\right).
$$
Indeed, order $J$, assigning members to their earliest hit there and then
to their earliest hit on the corresponding $W_x$. If they miss $J$ order
both differences and use their earliest hits. Earlier forbidden sites
are removed from the ground before applying the fixed-pair theorem.
Padding partner lists up to these sizes can only add nonnegative terms.
When the first pair of the first list is prescribed, its contribution
is 98 in this upper bound. When the first pair of the difference
lists is prescribed, its contribution is $98-j$.

| $m$ | $v$ | possible $j$ | $P$ | bound for $D$ |
|---:|---:|---:|---:|---:|
|4|2|1|7|674|
|5|2|1|9|862|
|4|3|1 or 2|10|959|

## Pair and triple members

The pair members form an intersecting graph, so are a star or at most
a triangle. In the star case all the leaves belong to any member
missing the center. Thus there are at most $m$ pair members.
If all three-term AP members have a common point, choose a size at
most $m$ avoider of that point. Each of its sites contributes at most
three triples by the fixed pair of sites. There are then at most $3m$
three-term AP members.

**Lemma.** An intersecting family of three-term APs without a common
point has at most 13 members.

First, any collection of three-term APs whose pairs of members share
at least two points has at most four members. If they share a fixed
pair, there are at most three. Otherwise take two members $abc,abd$
using juxtaposition for a set. Any member missing $a$ or $b$ must
consist of $c,d$ and one of $a,b$. Such a member then forces any
member through $ab$ into the same four sites.

We may therefore take two triples meeting just in $x$, with disjoint
remaining pairs $ab,cd$. Call the subfamily missing $x$ the family
$H$, which is nonempty. The degree of $x$ is at most nine since a
triple through $x$ must hit one fixed member of $H$ and there are at
most three triples through any pair.

We claim $|H|\le7$. Every member hits both $ab$ and $cd$. Within the
four sites there are at most two AP triples. Indeed the only possible
endpoint pairs in increasing index order are $(1,3),(1,4),(2,4)$.
If the first and last of these work the four sites are equally spaced
and the middle pair cannot work. Every other member of $H$ consists
of a cross pair plus one further point outside the four sites.
Group the cross pairs into the two matchings $ac,bd$ and $ad,bc$.
In a given matching, if both cross pairs occur with an outside point,
all their outside points must be identical by intersection, giving
at most two triples. If only one occurs we have at most three.
With two triples contained in the four sites, one matching has its
two different edges covered by those two triples. Indeed the omitted
sites of the two triples are different and some matching pairs them
to different partners. For that matching the outside count is at most
two even if just one edge is used, by the pair degree of three.
Hence in all cases $|H|\le7$.

If every two members of $H$ have intersection of size at least two,
the four-member bound gives the result. Otherwise take two members
of $H$ meeting only at $r$. Any triple through $x$ contains $r$ or
uses one point from each of their two disjoint remaining pairs.
Thus the degree of $x$ is at most $3+4=7$. At most six suffices.
In the equality case all four cross choices occur through $x$,
as do three different triples containing $x,r$. Each member of $H$
must then contain one complete side of those cross choices and
either contain $r$ or contain all three third points on the triples
through $x,r$. Hence at most two members of $H$ contain $r$ and at
most one misses it. This proves the lemma.

## Long progressions

In any fixed step $d$, all AP members of length at least five are
intervals on one residue line and have a common point. Put
$s=\lfloor 99/d\rfloor$. At most $Q(s,5)$ such APs are possible,
where $Q$ is the balanced endpoint count in [APFAST.md](APFAST.md).
Here this follows also by subtracting the number of intervals of
length at least five lying wholly to either side of the common
point. This subtracted count is minimized at a balanced split
by convexity of $\binom{\max(0,t-3)}2$ in the number $t$ of sites
on one side.

| Step | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10–11 | 12 | 13–14 | 15–16 | 17–19 | 20–24 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bound per step |2540|640|296|159|100|71|54|39|32|20|15|10|6|3|1|

Larger steps contribute zero. The sum is 4032, including 2540
from step one.

For $v=2$ and $m\le5$ we can therefore use
$$
 |\mathcal F|\le862+5+15+6\cdot9+4032=4968.
$$

## The case of a three-point transversal at $m=4$

Assume there is no pair member, as otherwise the preceding result
applies. Let $I$ count ordinary interval members. The number of
AP members of step other than one is bounded by
$13+6\cdot10+(4032-2540)=1565$.
All the ordinary intervals have length at least three, so put
$L=2547-I\ge0$, using $Q(99,3)=2547$. Then
$$
 |\mathcal F|\le959+1565+2547-L=5071-L.
$$
This suffices if $L\ge96$. Suppose $0\le L\le95$.

Choose a common point $p$ of the ordinary interval members.
Write $A,B$ for the greatest attained left and right extents
and $w=A+B$. Since $I\ge2452$ and $Q(97,3)=2447$, we have
$w\ge98$. If $w=98$, then $I\le Q(98,3)=2497$ and $L\ge50$.
Both $A,B$ are at least 40, since otherwise the full rectangle
would have at most $40\cdot61=2440$ cells.
The full rectangle has at most
$M=(A+1)(B+1)-I\le L+3\le98$ missing cells.
At least one interval has both extents at most nine, since there
are 100 such cells. Every member therefore hits the central region
$[p-9,p+9]$. In applying the witness argument here, take $V$ to
be a family member of size three so it too hits the central region.

If $J$ has a central site choose it first and order its avoider
with a central site first. Otherwise both differences have a
central site, and we order them first in their respective lists.
In either case there is a bucket of cost at least $98-j\ge96$
in the above bound for $D$ whose two prescribed sites are central.

For any such two sites, every interval extending at least nine to
both sides of $p$ contains them. Each side has at least 32 choices
of extent at least nine. At most $\lfloor M/32\rfloor$ of the
largest extents on either side can be absent among these intervals.
Their union thus leaves at most
$$
 h=99-w+2\lfloor M/32\rfloor
$$
ground sites outside. By the uncapped estimate of INTERIOR_PAIR,
the designated bucket costs at most $2h$, since the gap is at most
18 and each divisor poset for a positive integer at most 18 has
width at most two. This last assertion follows because the integer
is a prime power, 1, or one of $6,10,12,14,15,18$, each of the
latter being a prime power times a different prime.

For $L=0$, $h=0$. Otherwise
$2h\le2(99-w)+(L+3)/8\le L$ since $w=98$ requires $L\ge50$.
The saving of at least $96-L$ in a single bucket is sufficient.
Thus $|\mathcal F|\le4975$ for $(m,v)=(4,3)$.

## Additional step restrictions

If $G$ is the set of gaps of the $P$ witness pairs, any active step
$d$ divides at least one $g\in G$. Put $r_d=\min_{d\mid g,\ g\in G} g/d$.
The length on that step is at least $\max(v,1+r_d)$ when $v$ is
the minimum member size. Steps with no such gap are absent.
For arbitrary cutoffs $t_d\ge v-1$, put
$q_d(l)=Q(\lfloor99/d\rfloor,l)$. A bound on the total AP count is
$$
 \sum_d q_d(t_d+1)+
 \sum_{g\in G}\sum_{d\mid g}
 [q_d(\max(v,1+g/d))-q_d(t_d+1)]_+ .
$$
The second term can be replaced by the sum of the $P$ greatest
distinct-gap premiums. This follows by bounding the maximum premium
per step by the sum of the nonnegative premiums offered by all
distinct gaps. The simple arguments above do not require this
refinement.
