# An exact count through one prescribed avoider

On a finite integer support containing $0$, fix a family of distinct sets
and a member $B$ missing $0$. Write $S$ for the nonzero ground points
outside $B$. Two distinct members must meet in a nonempty arithmetic
progression (AP), allowing one or two terms. A rooted member contains
$0$. In a rooted member $A$, a pair of distinct nonzero offsets
$u,v$ is defective if $A$ does not contain the grid from the minimum to
the maximum of $0,u,v$ with step $\gcd(|u|,|v|)$. Call a rooted non-AP
exceptional if all its defective pairs lie in $S$.

Write $s=|S|$, and let $T$ count the unordered pairs of distinct nonzero
points meeting $B$.
Write $N$ for the number of rooted non-AP members **plus** the number
of rooted AP triples. There is no restriction on the other members.

**Theorem.** Holding the support and the nonempty set $B$ fixed, the
maximum over such families is

$$
\max N=T+E,\qquad
E=\sum_{h\in S}\left(
[2h\in B]([-2h\in S]+[4h\in S])
+[3h\in B][\{2h,3h/2,-3h,6h\}\subseteq S]\right),
$$

where brackets are indicators. A noninteger is never in $S$. We have

$$
E\le\max(0,2s-3).
$$

The correction is sharp. The number of exceptional rows alone, however,
has no uniform linear bound in $s$. This explains the need to count the
triples that exceptional rows rule out. Rooted APs of size at least four
are still outside the count. One cannot charge their covered pairs again
without checking for collisions.

## Upper bound

A good pair of nonzero points makes an AP with $0$. Charge each rooted
AP triple to its good pair, which meets $B$. Charge each nonexceptional
rooted non-AP to one defective pair meeting $B$. Its charge is private
since another rooted row containing the pair would give an AP
intersection containing the missing grid. These charges are disjoint.

Order $B$ by increasing absolute value, breaking ties arbitrarily. Group
the exceptional rows by their first hit $y$ in $B$. Within a group,
divide by $y$ so the fixed points become $0,1$. Every other point of
an exceptional row has its entire grid with $0,1$ present. Thus the
[fixed-pair label argument](pair-degree.md#two-kinds-of-labels) applies
directly without requiring the points to be shared. The labels are
injective within the group. We recall the properties that matter here.

* Each label has an integer $d\ge2$ and forces the whole central grid
  $C_d=\{0,1/d,\ldots,1\}$. There are $\varphi(d)$ distinct interior
  points of reduced denominator $d$. When $d\ge3$ each makes a bad
  pair with $1$.
* At $d=6,10,12$ use the same exterior repairs as in the
  [fixed-pair proof](pair-degree.md#assigning-points). They are distinct
  exterior points of the form $-1/k$ or $1+1/k$ with $k\ge2$, hence
  also give bad pairs with $1$. For every $d\ge3$ the interior points
  and these repairs suffice except for at most one label at $d=3$.
* At $d=2$ there are only two extension labels, one per side. The
  chosen extreme $z$ is an integer at most $-1$ or at least $2$,
  and the step-$1/2$ grid out to $z$ is incomplete. If $z\notin\{-1,2\}$,
  use $z$ itself. This is a bad pair with $1$, and no other assignments
  above use exterior integers.

Undo the normalization and charge the assigned rows to the pair of $y$
and their assigned point. Within a group the pairs are distinct.
Across groups the pair determines $y$ as its earliest point of $B$.
All these pairs lie in the charged row and are bad, so neither the
private charges nor the AP triples can conflict with them.

For the remaining rows use the following accounts in $S$.

1. For a remaining label at $d=2$, put $h=y/2\in S$, by the first-hit
   rule. Its unscaled extreme is $-2h$ or $4h$. This extreme also lies
   in $S$, since its pair with $h$ is defective and the row is
   exceptional. The possible two labels at $h$ use distinct extremes
   of strictly larger magnitude.
2. The possible single surplus at $d=3$ uses $h=y/3$. Both $h$ and
   $2h$ lie in $S$ by the first-hit rule. This account cannot coincide
   with one in the preceding case, which requires $2h\in B$. In fact
   this surplus requires a central label $b=6$ in the fixed-pair proof,
   which forces $C_2$ as well, so $3h/2\in S$.

The surplus at $d=3$ requires further conditions. It needs both
extension labels at $d=3$, whose rows contain $-1$ and $2$ respectively
in normalized coordinates, by their filled step-one grids. If $-y\in B$,
the left extension row must contain $-1/3$ in normalized coordinates,
by the hull with $1/3$. If $2y\in B$, the right extension row similarly
contains $4/3$. In either case use that exterior point for that row,
leaving two interior points for the other two labels. This cannot
collide with the other repairs. Only $d=6$ repairs use exterior
denominator three, and no row of this group contains $C_6$. Indeed
the central label $b=6$ forces $C_2,C_3$ and forbids $C_6$ in its
own row. Intersection with any row containing $C_6$ would force
$C_6$ back into that row by the AP property. Thus a genuine surplus
requires $-y,2y\in S$, giving exactly the second indicator in $E$.

This proves $N\le T+E$. Each $h$ contributes at most two units to $E$
and no more units than there are
points of $S$ of strictly larger magnitude. Ordering $S$ by decreasing
magnitude gives the bound $\sum_{i=1}^s\min(2,i-1)=\max(0,2s-3)$.

## Attainment for every prescribed avoider

Start with $B$ and all $T$ rooted triples meeting $B$. For each
contribution with $y=2h\in B$ add one row per available extreme.

| Condition | Added row |
| --- | --- |
| $-2h\in S$ | $\{0,y,h,-2h\}$ |
| $4h\in S$ | $\{0,y,h,4h\}$ |

For each contribution with $y=3h\in B$, write $h=2k$. Add all three
rows

$$
\{0,y,2k,3k,4k\},\quad
\{0,y,2k,4k,-6k\},\quad
\{0,y,2k,4k,12k\}.
$$

Delete the two triples $\{0,y,2k\}$ and $\{0,y,4k\}$ for this
contribution. Each displayed row is a non-AP and meets $B$ just at $y$.
The only non-AP rooted triples meeting $B$ inside an added row are the
two just deleted, as seen by testing $0,y$ with one other point.
Thus every retained triple is compatible with every added row.

For the same hit $y$, the two four-point rows share the step-$y/2$
grid from $0$ to $y$, and any two five-point rows share the
step-$y/3$ grid. Across the two sizes at that hit, besides $0,y$
the only possible common point is one of $y/2,-y,2y$, at most one
at a time. All these intersections are APs.

For different hits, two rows cannot share two points of $S$. Indeed
for an unordered pair of such points in an added row, divide the
point of larger magnitude by that of smaller magnitude. The possible
signed ratios are

$$
\begin{array}{c|c}
\text{four-point rows}&-2,\ 4\\
\text{five-point rows}&3/2,\ 4/3,\ 2,\ -3,\ -3/2,\ 6,\ 3 .
\end{array}
$$

Within each line, each ratio determines a unique pair of coefficients
of $h$ or $k$ respectively. Thus the actual pair determines the scale
and the hit $y$. Rows at distinct hits share just $0$ or $0$ and one
other point. The deleted triples also identify their hit by their
unique point in $B$. Each contribution therefore adds one net row,
proving attainment of $T+E$.

## Sharpness of the uniform estimate

For $m\ge0$ put $h_i=(-2)^i$, $S=\{h_0,\ldots,h_{m+1}\}$ and take the
interval $[-2^{m+1},2^{m+1}]$. Let $B$ consist of all nonzero points
outside $S$. Put $y_i=2h_i$ and take the rows

$$
\{0,y_i,h_i,h_{i+1}\}\quad(0\le i\le m),\qquad
\{0,y_i,h_i,h_{i+2}\}\quad(0\le i<m).
$$

In units of $h_i$ these are $\{-2,0,1,2\}$ and $\{0,1,2,4\}$.
Each meets $B$ only at $y_i$. Its two points in $S$ form a defective
pair, whereas $0,y_i$ and either of those points form an AP. The two
rows at one index meet in $\{0,h_i,2h_i\}$. Across distinct indices
the hits $y_i$ are distinct, and the index pairs $\{i,i+1\}$ and
$\{i,i+2\}$ are all different, so at most one nonzero point is shared.

Add $B$ and every triple through $0$ whose other pair meets $B$. Each
triple meets $B$ in one or two points, and two triples meet in one or
two points. When a triple lies inside one of the displayed rows it is
one of the APs just identified. Otherwise its intersection with that
row has at most two points and contains $0$. The total intersection is
empty since for each point of $B$ an added triple avoids it.

Thus $N=T+2m+1=T+2s-3$. For $s=0,1$ take all rooted triples meeting
$B$ and $B$ itself, on an interval with at least four nonzero points.

## No uniform linear bound on the number of exceptional rows

Fix $k\ge2$ primes in a set $P$, put $D=\prod_{p\in P}p$, and let $Q$
be all primes at most $D$. For an odd positive integer $M$ put

$$
H_M=\left\{\prod_{q\in Q}q^{a_q}:0\le a_q\le M,\ a_q\in\mathbb Z\right\},
\qquad d_h=\prod_{\substack{p\in P\\ v_p(h)\text{ odd}}}p,\quad t_h=h d_h .
$$

For each $h\in H_M$ and each prime $p\mid d_h$ take

$$
A_{h,p}=\{-ph\}\cup\{0,h,2h,\ldots,t_h\}.
$$

Use the interval $[-D\max H_M,D\max H_M]$. Let $S$ be the union of
the negative points $-ph$ and the positive points $ih$ with
$1\le i<d_h$. Take $B$ to be all nonzero points outside $S$.
Every $t_h$ has even valuations at the primes of $P$. For $ih$ to
have that property would require $d_h\mid i$. Thus no $t_h$ is in
$S$, even via a different row, and $A_{h,p}\cap B=\{t_h\}$.

The rows are distinct by their least positive point and their negative
point. Their nonnegative parts meet in a grid through zero with step
$\operatorname{lcm}(h,h')$. If two distinct rows share the negative
point, $ph=p'h'$ with $p\ne p'$, so this step equals $ph$. The shared
negative point simply extends that grid by one term. All intersections
are therefore APs. The total intersection is empty, as the choices
$h=p$ for different $p\in P$ give different hits $p^2$.

The pair $\{-ph,h\}$ is defective because $-h$ is missing. Every pair
through $t_h$ has its hull present. For a positive second point the hull
is contained in the step-$h$ grid, and for $-ph$ its step is $ph$
because $p\mid d_h$. Consequently every displayed row is exceptional.

Exactly half the elements of $H_M$ have odd valuation at each fixed
$p\in P$, so there are $k|H_M|/2$ exceptional rows. Every omitted point
has magnitude in $H_{M+L}$ for $L=\lfloor\log_2 D\rfloor$, since its
multiplier of $h$ is at most $D$. Hence

$$
\frac{\#\{\text{exceptional rows}\}}{|S|}
\ \ge\ \frac k4\left(\frac{M+1}{M+L+1}\right)^{|Q|}.
$$

For fixed $k$ the lower bound tends to $k/4$ as $M$ grows through odd
integers. Taking $k$ arbitrarily large rules out every absolute linear
bound. This does **not** show an unbounded loss in the first count.
The longer grids can forbid many triples touching $B$, a source of
compensation ignored when counting exceptional rows alone.

## Independent finite check

Run the following from this directory.

~~~sh
python3 -OB check_omission_obstruction.py
~~~

For each fixed root and nonempty $B$, it suffices to retain $B$ and
the members counted by $N$. Start with all $T$ triples. For any chosen
set of larger rooted non-AP rows, the only forbidden triples are
non-AP triples contained in at least one of these rows. The excess is
the number of chosen rows minus the number of different forbidden
triples. A row containing such a triple that lies inside no AP subset
of the row may be discarded, since no other compatible row can contain
that triple. Deleting the row restores at least one triple. The code
enumerates the compatible subfamilies of the remaining rows, maximizing
the excess without using the label construction.

On the full intervals of orders 3 through 9 all 4,050 root and avoider
choices passed the exact formula and the uniform estimate. The excess
was positive for 1,004 choices. The largest excess at each order was
respectively $0,0,1,1,2,2,3$. The code also checks the 63 nonempty
avoiders at root zero on $\{-6,0,2,3,4,6,12\}$. This tests the second
indicator at $y=6$ in a support small enough for enumeration. All 63
checks passed, with 12 positive excesses and maximum excess three.
