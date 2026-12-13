# Joint mark bounds at steps d and 2d

**Written argument for review.** This is a refinement of the pivot
terms in [MARKS.md](MARKS.md). It uses the same fixed choice of one
longest arithmetic progression (AP) per selected member. It does not
give a numerical cutoff by itself.

## What can be charged together

Use the hypotheses and notation of [MARKS.md](MARKS.md), in particular
$k\ge1$, $a\ge 2k+1$, $D=\lfloor(n-1)/a\rfloor$ and
$D_2=\lfloor(n-1)/(2a-k)\rfloor$. For each step $d$ choose a subfamily
$H_d$ of the selected members whose cores have step $d$ and contain a
fixed pivot $t_d$. The subfamily may be empty. Every core has at least
$a+1$ points. Every member has at most $u$ points, including one to $k$
marks outside its core. In particular every core of $H_d$ has at most
$s_d-1$ sites, where

$$
s_d=\min\{u,\lfloor(n-1)/d\rfloor+1+k\}.
$$

Write $A_d$ for the points marked at least once in $H_d$ and $B_d$
for the points marked twice. A point cannot be marked three times in
one pivot population, by the overlap argument in MARKS.md. Hence the
mark total in $H_d$ is $|A_d|+|B_d|$. Define the eligible sets

$$
U_d=\{x:n-z_x\ge(a-k-2)d+2\},\qquad
V_d=\{x:n-z_x\ge(2a-2k-2)d+2\}.
$$

Here $z_x$ is the size of the interval zone in MARKS.md. Its zone
bound gives $A_d\subseteq U_d$ and $B_d\subseteq V_d$, with $B_d$
empty for $d>D_2$. Crucially $V_d\subseteq U_{2d}$. Put
$J=\lfloor D/2\rfloor\le D_2$. For $d\le J$ define

$$
\begin{aligned}
X_d&=2k\,\#\{r:2\le r\le k+1,\ r\mid d\},\\
Y_d&=\begin{cases}
2& k=1,\\
\max\{k s_{2d},\,2(k-1)(s_d-1)\}& k\ge2,
\end{cases}\\
E_d&=X_d+Y_d .
\end{aligned}
$$

The joint bound is

$$
|B_d\cap A_{2d}|\le E_d,\qquad
|B_d|+|A_{2d}|\le |U_{2d}|+\min\{|V_d|,E_d\}.
\tag{1}
$$

Thus a second charge at $d$ normally uses a vacant first slot at $2d$.
The map $d\mapsto 2d$ is injective. A step may be the target of one
such comparison and the source of another, since these use its first
and second slots respectively. No division into disjoint pairs of
steps is required. In particular the error in (1) for $k=1$ is at
most $2+2\mathbf1_{2\mid d}$.

## Exceptional duplicate marks at step d

Fix a duplicate mark $x$, put $t=t_d$, and let $P,Q$ be its two
cores. Both contain $t$. If they have at least two common points then
their members' intersection is an AP containing adjacent $d$-grid
sites, so its step is $d/r$ for an integer $r\mid d$. The point $x$
cannot lie on the $d$-grid through $t$. Otherwise the intersection
contains the whole $d$-grid segment from $t$ to $x$, extending a
longest core. Thus $r\ge2$. Between two adjacent common grid sites
there are $r-1$ non-grid points, all marks of both rows. Consequently
$r\le k+1$. For each sign and $r$, $x$ is one of the first $k$ non-grid
points along the progression from $t$ in steps $\pm d/r$, since every
earlier non-grid point is also marked in both rows. This gives $X_d$.

For every remaining duplicate, $P\cap Q=\{t\}$. As these are intervals
on the same line through $t$ of length at least $a+1$, one extends
only left from $t$ and one only right. Call them the left and right
cores of $x$. Distinct left members of such duplicates have disjoint
mark sets. Otherwise they would share at least $a+1$ core sites and
a mark, impossible by the shared-mark overlap bound $k+1$ in MARKS.md.
The same holds for distinct right members.

No such remaining duplicate $x$ lies on **any** core in $H_d$. This
is automatic off the grid. On the grid, a core containing $x$ and $t$
also contains the first $d$-neighbor of $t$ toward $x$. The corresponding
one-sided member marked $x$ contains that neighbor too. The two
different members therefore meet in an AP containing $t$, this neighbor
and $x$. This again extends the marked member's longest core.

## A common mark at the two steps

Consider a remaining duplicate $x$ at $d$ also marked in $H_{2d}$.
Choose one member $T_x$ in $H_{2d}$ marking $x$. A $d$-core and a
$2d$-core having common mark $x$ can share at most
$\lfloor k/2\rfloor+1$ core sites. Indeed, if they share two or more,
the shared sites form a consecutive segment on the $2d$-grid. The
members' intersection has step $2d/r$. For $r=1$ it extends the
$2d$-core to $x$, and for $r=2$ it extends the $d$-core to $x$. Both
are impossible. For $r\ge3$ each gap between adjacent shared sites
requires at least two marks of the $2d$-member, giving the bound.

If the two pivot lines are compatible, the $2d$-line lies on the
$d$-grid. The closed real span of the core of $T_x$ cannot contain
$t$. If it did, that span would reach at least $ad$ to one side of
$t$. The corresponding one-sided $d$-core extends at least $ad$ in
that direction. They would have at least $\lfloor(a+1)/2\rfloor$
common sites, more than $\lfloor k/2\rfloor+1$ since $a\ge2k+1$.
Every $T_x$ core contains the same pivot $t_{2d}$, so all these
spans lie strictly on the same side of $t$. Reflect if necessary to
make it the right side. If the lines are incompatible, they share
no site at all and no reflection is needed.

In either case **every chosen $T_x$ core misses every left core**
of the remaining duplicates under consideration. Let $Z$ be their
set of marks $x$ and let $L$ be the union of their left cores. We may
assume $Z$ is nonempty. The left cores end at $t$ on the same line,
so $|L|\le s_d-1$. We have $Z\cap L=\varnothing$.

For $k=1$, take distinct $x,y\in Z$. The left member of $y$ and
$T_x$ must meet. Their cores are disjoint and $x\notin L$, so $y$
belongs to the core of $T_x$. Thus each $T_x$ core contains every
other point of $Z$ and omits its own point. Three such points are
impossible since the middle would have to belong to the interval on
the $2d$-line between the other two. This gives $|Z|\le2$.

For general $k$ there are two cases.

1. Some chosen $T_x$ misses $L$ altogether. Every distinct left member
   then meets $T_x$ at its own mark. Their mark sets are pairwise
   disjoint, so there are at most $s_{2d}$ distinct left members, and
   they account for at most $ks_{2d}$ points of $Z$.
2. Every chosen $T_x$ meets $L$ at a mark. At most $2|L|$ distinct
   chosen members are possible by the pivot multiplicity at step
   $2d$. Each has at most $k-1$ marks in $Z$, since at least one of
   its marks lies in $L$, disjoint from $Z$. This gives the other
   bound $2(k-1)(s_d-1)$.

Adding back the exceptional marks proves the first inequality of
(1). Its second inequality follows by taking the union inside $U_{2d}$.

## Optional refinement using the eligible end intervals

Under [FRINGE.md](FRINGE.md), define
$R(m,h)=\lfloor(m+2h-2)/h\rfloor$ for $m>0$ and $R(0,h)=0$.
If $t_{1,d}$ bounds the number of eligible points in $U_d$, the
two end intervals contain at most $R(t_{1,d},h)$ points on any
step-$h$ line. In the first case above, each left member meets the
fixed $T_x$ at a mark eligible for **step $d$**, while the core of
$T_x$ has step $2d$. In the second case the marks in $L$ must be
eligible for **step $2d$**, while $L$ has step $d$. Thus for $k\ge2$
one can use

$$
Y_d=\max\left\{
k\min(s_{2d},k+R(t_{1,d},2d)),\
2(k-1)\min(s_d-1,R(t_{1,2d},d))
\right\}.
$$

The two step indices in each term are intentional. These substitutions
require an actual end-interval restriction, or a superset consisting of
two end intervals. Cardinality alone does not give the residue bound.

## Numerical use with bounds on slots

Let $t_{1,d}\ge |U_d|$ and $t_{2,d}\ge |V_d|$ be upper bounds, the
latter used only up to $D_2$. They need not be exact or attained.
The total pivot charge is at most

$$
\sum_{d=1}^{D} t_{1,d}+
\sum_{d=1}^{J}\min(t_{2,d},E_d)+
\sum_{d=J+1}^{D_2} t_{2,d}.
\tag{2}
$$

This also permits replacing the first sum by any aggregate upper
bound $T_1$ on $\sum_{d\le D}|U_d|$. If only aggregate bounds $T_1,T_2$
are available the result is at most

$$
T_1+\min\{T_2,\ \sum_{d\le J} E_d+n(D_2-J)\}.
\tag{3}
$$

One can interpolate any single comparison in (2) by choosing
$0\le \theta_d\le1$ and using
$(1-\theta_d)t_{2,d}+\theta_d E_d$ in place of its minimum. Another
aggregate option is to use $U_d$ also at fictitious steps $D<d\le2D_2$,
with no actual pivot there, and bound the whole charge by
$\sum_{d\le\max(D,2D_2)}|U_d|+\sum_{d\le J}E_d$.

## Accounting for steps without a pivot

The formulas above bound actual pivot charges. They can be used
directly with the unconditional residual $T_d$ of MARKS.md. A sharper
implementation may choose a fixed decomposition for each step, with
either a guaranteed pivot and residual bound $L_d$, or the alternative
of a pivot and residual $H_d(C_0)$ versus a bound $A_d(C_0)$ on that
step's entire population. In this paragraph the subscripted cost
letters refer to MARKS.md.

For the latter choice let $b_d=1$ denote the pivot branch and $b_d=0$
the whole-population branch. Use $b_d=1$ for a guaranteed pivot.
Let $c_d(1)$ be the applicable residual bound, and $c_d(0)$ the
whole-population bound. For any such choices the total mark bound is
the maximum over the permitted binary states of

$$
\sum_{d=1}^{D}\big(c_d(b_d)+b_d t_{1,d}\big)
+\sum_{d=1}^{D_2} b_d
\left(t_{2,d}-\mathbf1_{d\le J} b_{2d}
 (t_{2,d}-E_d)_+\right).
\tag{4}
$$

For $d>J$ the correction is defined to be zero. Indeed (1) applies
whenever both branches are active. Otherwise keep the full allowance
of the active branch, if any. This maximum separates into chains
$q,2q,4q,\ldots$ for odd $q$, with a two-state recurrence. For a
coarser independent bound choose
$0\le\lambda_d\le(t_{2,d}-E_d)_+$ on $d\le J$, and set all undefined
$\lambda$ and $t_{2,d}$ to zero. Then (4) is at most the sum over $d$
of

$$
\max\left\{c_d(1)+t_{1,d}+t_{2,d}-\lambda_d,\quad
 c_d(0)+\lambda_{d/2}\right\},
$$

omitting the second term for a guaranteed pivot. This follows from
$b_d b_{2d}\ge b_d+b_{2d}-1$. It restores the incoming discount if
the target pivot is absent. If using an aggregate first-slot bound
$T_1$ instead, replace $\sum b_d t_{1,d}$ in (4) by
$T_1-\sum(1-b_d)l_{1,d}$ for **lower** bounds $l_{1,d}\le|U_d|$,
including the safe choice zero. Upper bounds on unused slots cannot
be subtracted as if those slots were known to exist.

## Implementation and rounding

The function `mark(n, a, k, top, w, M)` in [dyadic.py](dyadic.py)
uses the per-step version of (4). Here $u$ is the upper member size
called `top` in the code, $w$ is a lower bound on the span of
the chosen interval union, and $M$ is an upper bound on the missing
cells. For a test $z_x\le L$ the end-interval allowance in FRINGE.md
is monotone in the required directions. For $1\le L<W$, set $g=W-L$,
where $W$ is the actual union length. Before rounding and capping at
$n$, the allowance is

$$
n-L+
\begin{cases}
g-2\sqrt{g^2-M} & M<g^2,\\
M/g & M\ge g^2 .
\end{cases}
$$

The expressions agree at the join and are nonincreasing with $g$,
nondecreasing with $M$. The allowance is $n$ for $L\ge W$ and zero
for $L<1$. Thus using $W=w+1$ and the supplied upper bound on $M$
is safe. With no interval information, $w=0$ gives all ground points
whenever $L\ge1$. For a positive integer $y$, the square-root ceiling
is $1+\lfloor\sqrt{y-1}\rfloor$.

For each step the implementation considers both decompositions in
MARKS.md with the eligible-site substitutions in FRINGE.md and
$C_0=s'o$. The high-depth estimate uses $h'=Xo$ when a looser bound
is convenient. Write $G_d(q)$ for the cost on the chain starting at
$d$, where the first slots at $d$ receive a discount $q$ if its
pivot branch is used. Write $P=t_{1,d}+t_{2,d}$ and
$r=(t_{2,d}-E_d)_+$ when $2d\le D$. Put
$C=P+G_{2d}(r)$, $C'=G_{2d}(0)$, with both child costs zero beyond
the end of the chain. Then

$$
G_d(q)=\min\left\{L_d+C-q,\quad
 \max\{A_d+C',\,H_d+C-q\}\right\}.
$$

This recurrence is valid by induction on chain length. For any
already chosen pivot at the parent, either decomposition at the
child is valid. In a pivot branch its first slots can be combined
with the parent's doubles by (1), and it can in turn offer its own
doubles to the next child. In a whole-population branch neither
discount applies. The calculation charges the parent's doubles at
full allowance and places the saving on the child. In particular
$G_d(q)$ is an accounting term within the joint bound, not a
standalone bound for the child population when $q>0$.
If the first-slot allowance vanishes the step contains no marked
member, and passing to the child without a discount suffices.
Finally sum $G_d(0)$ over odd $d\le D$.
