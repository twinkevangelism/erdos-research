# A score inequality without eight-term progressions

Let $S$ be a nonempty finite set of integers of size $m$. Let $a_j$ count
the $j$-term arithmetic progressions contained in $S$, with positive step.
Put

$$
q(S)=\binom{m-1}{2}-a_3-a_4-a_6 .
$$

**Claim.** If $S$ contains no eight-term progression, then $q(S)>0$ for
every nonprogression. On progressions its values are $0$ for lengths one
through six and $-1$ for length seven.

The starting point is the [run forest of Cameron-Lyons](https://github.com/Cameron-Lyons/formal-math-lab/blob/90160aa816e0ae27a5177aff3450d52c9ae2b89e/erdos-272-fourteen/score.md).
That argument proves the assertion when no seven-term progression occurs.
The proof below addresses $m\ge 8$. In this case $S$ cannot itself be a
progression. For $m\le 7$, the only additional case is a seven-term
progression, with $(a_3,a_4,a_6)=(9,5,2)$.

## Counting runs and missed reflections

For each positive integer $g$, take the maximal runs of step $g$ in $S$.
Write $H_g,L_g$ for the numbers having at least three, respectively at
least six, points. Set $L_{g/2}=0$ when $g$ is odd. Then

$$
R=\sum_g(H_g-L_{g/2})=a_3-a_4-a_6+a_7.
$$

The identity follows by counting consecutive windows in each run. The
summand $H_g-L_{g/2}$ counts components of a forest on the $H_g$ long
enough runs. For even $g$, join the two alternating $g$-runs of each
maximal $g/2$-run with at least six points. Their closed intervals overlap.
In each residue modulo $g/2$, the two classes modulo $g$ each give
disjoint intervals. A shortest-right-endpoint interval on a cycle would
have two neighbours of the same class containing this endpoint, which
is impossible. Two different $g/2$-runs cannot give the same edge, since
the overlap contains all intermediate points of the residue modulo $g/2$
and meets the interior of both runs. For odd $g$ the forest has no edges.

Thus a triple with centre $v$ and step $g$ marks one component at $g$.
Two marks with this step can coincide only if **their centres differ by
an integer multiple of $g/2$**. We use only this necessary condition.

Take the lower median $x$, its successor $y$, and $e=y-x$. Write
$h=\lfloor(m-1)/2\rfloor$ and let $k$ count the points to the right of
$y$, so $k=h$ or $h-1$. There are $h$ points left of $x$ and $h,k\ge3$.
For a point $v\le x$, each point on its left without its reflection about
$v$ contributes one deficit. For $v\ge y$ count the missing reflections
of points on its right. Write $\delta_v$ for the deficit at $v$,
$\Delta=\sum_v\delta_v$, and $f_v$ for the number of triples centred
there. The side counted is always a shorter side, allowing ties. Hence

$$
f_x=h-\delta_x,\quad f_y=k-\delta_y,\quad
\Delta=\lfloor(m-1)^2/4\rfloor-a_3,\quad
q=2\Delta+R-h-a_7 .
$$

## Paying for the seven-term progressions

Each seven-term progression is a maximal run. Write it as
$z+u[-3,3]$ with $u>0$.

* If $z+u\le x$, the point $z+u$ lacks the reflection of $z-2u$.
  The missing point is $z+4u$. If $z-u\ge y$, use the corresponding
  right-hand deficit at $z-u$. Each charged deficit determines the
  progression uniquely. Write $b$ for the number so charged. Then
  $b\le\Delta$.
* Every remaining progression satisfies $y-u\le z\le x+u$. Call these
  central. Write $r_x,r_y$ for the numbers centred exactly at $x,y$,
  respectively, and $s$ for the number centred elsewhere.

Mark the $f_x+f_y$ triples at the medians. At most $t$ pairs of these
marks can coincide, where $t$ is the number of gaps among $e,2e$ that
occur at both medians. Indeed the gap must be at least $e$ and must
divide $2e$. For each of the $s$ other central progressions mark its
triple of step $3u$. These marks are new, since their centres differ
from $x$ and $y$ by positive distances at most $u$. They also differ
from one another. At a fixed $u$, the centre span is at most $2u-e$,
so a collision would force two centres at distance $3u/2$. In units
of $u/2$ the two progressions would be
$\{-6,-4,-2,0,2,4,6\}$ and $\{-3,-1,1,3,5,7,9\}$. Their union
contains eight consecutive terms.

It follows that $R\ge f_x+f_y-t+s$ and

$$
q\ge k-t-r_x-r_y+(\Delta-b)+
\sum_{v\notin\{x,y\}}\delta_v. \tag{1}
$$

Every additional distinct mark raises this lower bound by one.
At each median $v$, let $D_v$ consist of the steps of its central
seven-term progressions. The $2r_v$ distances $d,2d$ for $d\in D_v$
are distinct, since progressions at both $d$ and $2d$ would extend
the first to an eight-term progression. If $r_v>0$, there is also the
larger distance $3\max D_v$. All these distances yield triples at $v$.
Put $p_x=h-2r_x$ and $p_y=k-2r_y$.

1. If $t=0$, both $p_v\ge1$. Since $h\le k+1$, this gives
   $r_x+r_y\le k-1$ and $q\ge1$.
2. If $t=1$, the common gap must be $e$. A common gap $2e$ forces
   both triples of gap $e$ as well. A central progression of step
   $e$ at either median would also force $t=2$. Thus the distance $e$
   is extra at each median, giving $p_v\ge2$ (also true if $r_v=0$).
   Now $r_x+r_y\le k-2$, again giving $q\ge1$.
3. If $t=2$, the six points $x+e[-2,3]$ occur. At most one median
   supports a seven-term progression of step $e$. At most one supports
   one of step $2e$, since two such progressions would interlace. If
   neither median supports a progression of step $e$, both $p_v\ge2$ due to the
   extra distance $e$, and at least one $p_v\ge3$ due to $2e$ as well.
   If step $e$ occurs but the opposite median lacks step $2e$, that
   median has $p_v\ge3$, while the first has $p_v\ge1$. In both cases
   $p_x+p_y\ge4$, so $r_x+r_y\le k-2$ and $q\ge0$.

   In the remaining case use coordinates in units of $e$ with the
   step-$e$ centre at $0$ and the other median at $1$, reflecting the
   axis if needed. The points $[-3,3]$ and $\pm5$ occur, but $\pm4$
   are absent. The triples of gap $3$ centred at $-2,2$ give two extra
   marks. They differ from one another and from the mark at $0$ modulo
   $3/2$. There is no gap-$3$ triple at $1$, and no shifted central
   progression of step $1$ since its centre would be between adjacent
   medians. These two marks and $r_x+r_y\le k-1$ give $q\ge1$.

## Ruling out equality

Suppose $q=0$. We have $t=2$, every deficit is charged by a seven-term
progression, and there is no room for any extra mark. Use coordinates
with the medians $0,1$. Orient the axis so that if either median supports
a step-one seven-term progression then that centre is $0$. The outward
sides used for $\delta_x,\delta_y$ remain the same after reflection.

Every point has integral coordinates. Otherwise choose a nonintegral
point with smallest distance $r$ from the nearer median. Its reflection
about that median is either in the open median gap or a nonintegral
point nearer the other median. Both are impossible. The resulting
deficit requires a seven-term progression of step $r/3$, giving an
outward point at the smaller nonintegral distance $r/3$.

If neither median supports a step-one seven-term progression, the
six points $[-2,3]$ occur and $-3,4$ are absent. Choose an exterior
point with smallest distance $r\ge4$ from its nearer median. Its
reflection has smaller exterior distance $r-1$. If absent, the charged
deficit gives an exterior point on the original side at distance
$2r/3>2$, again smaller.

Otherwise $[-3,3]$ occurs and $\pm4$ are absent. Neither $5$ nor $-5$
can occur, since the mark at $2$ or $-2$ of gap $3$ would be extra
as above. Take the smallest absolute value $r\ge6$ of an exterior
point. If $r$ occurs, reflect it about $1$. The point $2-r$ is absent,
so there is a progression of step $(r-1)/3$ giving the point
$1+2(r-1)/3$ strictly between $3$ and $r$. If only $-r$ occurs, its
reflection at $0$ is absent and the resulting progression gives
$-2r/3$, again impossible. In both cases an exterior point must exist
because $m\ge8$. This proves strict positivity.

## Consequence for the incidence argument

In the setting of [the short-progression argument](SHORT.md),
one may allow seven-term progressions *inside nonprogression members*
provided that no member contains an eight-term progression, no member
is itself a seven-term progression, and every distinct intersection has
at most six points. Then the diagonal is nonnegative, with zeros only
on progressions of length at most six. The incidence argument and
elimination of short rows give $|\mathcal F|\le|\partial_2\mathcal F|+1$.
The score still takes value $-1$ on a seven-term progression, which
prevents the same argument for arbitrary long members or intersections.

## A further extension by cancellation of identical columns

Let $\mathcal F$ consist of distinct nonempty subsets of $[n]$. Suppose
each pair of distinct members intersects in a nonempty progression and
the total intersection is empty. Pair members are allowed. Assume that no
member contains an eight-term progression. Call a progression covered
when some member contains it. Impose one additional hypothesis.

> Every covered seven-term progression $Q$ has a six-term endpoint trim
> $T(Q)$ such that every member containing $T(Q)$ contains $Q$.

Then $|\mathcal F|\le|\partial_2\mathcal F|+1$. In fact the hypothesis
is needed only for a seven-term progression that is either itself a
member or lies in at least two members.

To see this, write $P,V,T_j$ for incidence of pairs in the shadow,
points and covered $j$-term progressions. The matrix

$$
PP^{\mathsf T}+\mathbf 1\mathbf 1^{\mathsf T}
-VV^{\mathsf T}-T_3T_3^{\mathsf T}-T_4T_4^{\mathsf T}
=\operatorname{diag}(q(S)+a_7(S))
+T_6T_6^{\mathsf T}-T_7T_7^{\mathsf T}
$$

has this form because $q+a_7$ vanishes on every possible distinct
intersection. If a column of $T_7$ occurs in only one row and that
row is a nonprogression, subtract the column's outer product directly
from the diagonal. After all such subtractions the diagonal remains
strictly positive on nonprogressions, by the score inequality. It is
zero on all progressions.

For each remaining $Q$, its column equals the column of $T(Q)$.
The matching is injective. If two distinct seven-term progressions
used the same trim, a row containing that trim would contain both
one-step extensions, hence an eight-term progression. Cancel these
outer products. A row dependence of $[P,\mathbf1]$ is therefore
supported on progressions of lengths two to seven, with zero column
sums for points, three- and four-term progressions, and the remaining
six-term columns. A singleton would force a common point.

Write $z$ for this dependence. If $\{i,j\}$ is a member, every row
meets it. Thus the incidence column of **any** triple $\{i,j,t\}$
with $t$ distinct from $i,j$ is $P_{it}+P_{jt}-V_t$. Its weighted
sum vanishes even when the triple is not a progression. A pair
outside the shadow is interpreted as a zero column.

We give the elimination argument explicitly, following the
[alternating gap test of Joshua Bie](https://github.com/notesbyjoshua/Lean-Proofs/blob/ffbfbb4b67d934671d5ccecf81ada2680f1c769f/Erdos%20272/Nonstarred/EndpointAnchors/Proof.md).
For a pair $p$ subtract from its incidence column the columns of all
three-term progressions containing $p$, then add the column of each
four-term progression $U$ through $p$ times the number of three-term
progressions in $U$ through $p$ minus one. The modified column still
has weighted sum zero. Its entry on a progression $A$ is zero unless
$p\subseteq A$. If the pair gap is $j$ steps of $A$ and the remaining
left and right extents are $l,r$ steps, its entry is

$$
\mathbf1_{l<j,\,r<j}-\mathbf1_{2\mid j}-\mathbf1_{3\mid j}.
$$

Indeed the midpoint and the two one-sided extensions account for
the triples. A four-term progression contributes $+1$ for its middle
pair and $-1$ for its extreme pair. This corrects the double deduction
of two one-sided extensions and subtracts the thirds case.

The three- and four-term rows now vanish in every modified column.
A five-term row contributes $-1$ on the two pairs from its centre to
its ends, and zero otherwise. For any gap $g$ and residue modulo $g$,
sum the modified columns of pairs at that gap and residue with alternating
signs along the residue class. This eliminates the five-term rows.

Suppose some six- or seven-term row has nonzero weight. Take the
largest step $d$ among these rows. There is a seven-term row of step
$d$ with nonzero weight. Indeed a six-term member cannot be a cancelled
trim, because it does not contain its own seven-term extension. Its
column sum forces a supported seven-term extension of the same step.

In the alternating sums for gap $6d$, apart from pair members, the
only possible contributors are the extreme pairs of supported
seven-term rows of step $d$, each with entry $-1$. Fix one such row
$A$ and write its points in affine coordinates as $0,1,\ldots,6$,
so distances are in units of $d$. Any pair member in this alternating
sum must meet $A$, hence is one of
$\{-6,0\},\{0,6\},\{6,12\}$. None is possible.

* If $\{0,6\}$ is a member, the preceding triple identity applies to
  $\{0,1,6\}$. Its only possible supported row is $A$, a contradiction.
* If $\{-6,0\}$ is a member, every supported row through $\{1,6\}$
  must contain $0$ or $-6$. The former forces $A$ and the latter is
  impossible, since $-6,1,6$ require at least thirteen terms. Thus
  the pair column of $\{1,6\}$ forces $z_A=0$.
* Reflection rules out $\{6,12\}$.

In these tests the least possible number of terms is obtained by taking
the greatest common divisor of the indicated coordinate gaps as step.
Any progression containing the three points has that step or an integer
subdivision of it, even when other ground points have fractional coordinates.

The supported seven-term rows of step $d$ all meet, so their starts
are congruent modulo $d$ and span at most $6d$. Cancellation therefore
requires precisely two such rows, touching at a point $w$.

Each of these two rows has exactly one uncancelled six-term trim.
The other trim cannot have been cancelled for a different progression,
since the row itself would then contain that progression. The column of
the uncancelled trim forces the trim itself to be a supported member
with the opposite weight. No other supported extension could balance
it, since such an extension would be a third seven-term row of step
$d$. The supported trim must contain $w$ to meet the other seven-term
row. Conversely every supported six-term row of step $d$ is among
these trims.

At gap $5d$, the contributions at step $d$ now reduce to the two pairs
$\{w-6d,w-d\}$ and $\{w+d,w+6d\}$, both with nonzero weights.
Their starts are in different residue classes modulo $5d$. The only
possible pair members in these two alternating sums must meet both
seven-term rows. With $w=0$ and unit $d$, these pairs are
$\{-4,1\}$ and $\{-1,4\}$. In the first case, a supported row through
$\{0,6\}$ must contain $1$ or $-4$. The first choice forces the right
seven-term row. The second would require a progression with at least
six terms at step $2d$ or at least eleven terms at a smaller step.
Both possibilities are excluded by maximality of $d$ and the support
length bound. The pair column of $\{0,6\}$ therefore forces the right
row to have weight zero. Reflection excludes the other pair.

Thus the only possible additional contributors are seven-term rows with step
$e=5d/6$ when integral. Their starts are all congruent modulo $e$,
whereas the two displayed starts differ by $7d$, not a multiple of
$e$. Since $5d=6e$, at least one alternating sum cannot vanish. This
contradiction eliminates all long rows.

The [short-row elimination](SHORT.md#eliminating-the-short-ap-rows)
now applies verbatim. It needs only the zero pair, three- and four-term
column sums, pairwise nonempty progression intersections and the absence
of a common point. Its five-term windows would force two pair members
through a common centre and a middle triple, impossible for a member
avoiding that centre. Thus $[P,\mathbf1]$ has full row rank, as claimed.

In particular, when no member contains an eight-term progression, a
violation of the shadow bound needs a seven-term progression $Q$ that is a member or
is covered by at least two members, and each of its two trims must
occur in a member missing the other endpoint of $Q$.
