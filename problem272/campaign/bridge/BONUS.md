# Capped defect through a fixed pair

Let $U\subseteq [n]$ have $w$ points and let $\mathcal A$ be a family
of distinct subsets of $U$, all containing the same $x<y$ with gap
$g=y-x$. Intersections of distinct members must be arithmetic
progressions (APs). Let $2\le v\le w$ be a lower bound for their sizes,
with default $v=2$. Write $e(A)$ for $|A|$ minus the size of its
largest contained AP.

**Claim for review.** For any positive integer cap $K$,

$$
 \sum_{A\in\mathcal A}\min(K,e(A))\le w+\beta(n,g,K,v).
$$

The formula below depends on $n$ only as an upper bound on the length
of the original interval. It uses $w$ separately, so earlier forbidden
hits in an ordered partition can be removed from $U$. The proof uses
the [shared-part labeling argument](../../pair-degree.md) and the
capped charge in Li Xiang's
[ExclusivePair.lean](https://github.com/lixiang90/Erdos272/blob/e73774037872e5668a87099153c070d812d2c9f9/formal/Erdos272/Counting/N2100/ExclusivePair.lean).
Here the counts depend on the occupied divisors and the lengths of
exterior prefixes. This note gives a written proof with integer checks.

## The formula

Consider each divisor-closed set $D$ of divisors of $g$ containing 1.
Set

- $b$ equal to the number of divisors $d\notin D$ with at least two
  different prime factors and $d/p\in D$ for every prime $p\mid d$.
- $t_q$ equal to the number of primes $p$ with $pq\in D$.
- $I=2+\sum_{d\in D,\ d>1}\varphi(d)$, where $\varphi$ is Euler's totient.

For each $q$ with $t_q>0$, define

$$
 F_q(u)=\#\{1\le i\le u:\gcd(i,q)=1\},\qquad
 B_q=\min\left(2K,\left\lfloor \frac{n-1-g}{g/q}\right\rfloor\right),
 \qquad
 M_q=\min_{\substack{0\le u,v'\le K\\u+v'=B_q}}
       (F_q(u)+F_q(v')).
$$

All indices are integral. The bonus is

$$
 \beta=\max\left\{-\max(2,v-K),\
 \max_D\left[Kb+\sum_{t_q>0}t_qB_q
       -\max\left(I+\sum_{t_q>0}M_q,\ v-K+1\right)\right]\right\}.
$$

## Proof

With at most one row the left side is at most $\min(K,w-2)$.
This suffices since $w\ge v$. Otherwise let $W$ consist of all points
appearing in at least two rows. For each row $A$ put $P=A\cap W$ and
$p_A=|A\setminus W|$. These private points are disjoint across rows,
so $\sum p_A\le w-|W|$. Define the residual
$r_A=\max(0,\min(K,e(A))-p_A)$, which satisfies
$r_A\le\min(K,e(P))$ by taking a longest AP in $P$.

If every residual is zero we save at least $|W|\ge 2$ from $w$.
If also $|W|<v-K$, then any one row uses at least $v-|W|$ private
points but pays at most $K$, saving at least $v-K$ in total.
This gives the first term of the maximum. Otherwise some residual
is positive and thus $|W|\ge v-K+1$.

Normalize $x,y$ to $0,1$. For any $z\in P$ of reduced denominator
$q$, another row contains $z$. Its intersection with $A$ is an AP
containing $0,1,z$, hence has step $1/h$ with $q\mid h$. Thus $P$
contains the whole step-$1/q$ grid from the least to the greatest of
$0,1,z$. All denominators divide $g$.

Write $C_d=\{0,1/d,\ldots,1\}$ and $J(P)=\{d:C_d\subseteq P\}$.
Then $D=\bigcup_P J(P)$ is divisor-closed and contains 1. Its occupied
interior grids and both endpoints use $I$ distinct points of $W$.
For each row put $j=\operatorname{lcm}J(P)$.

**Missing central grids.** If $j\notin J(P)$, choose the least divisor
$d$ of $j$ missing from $J(P)$. Every proper divisor is in $J(P)$ and
$d$ cannot be a prime power, since it would divide some element of
$J(P)$. In fact $d\notin D$. Any other row containing $C_d$ would share
$C_{d/p},C_{d/p'}$ for two distinct prime factors $p,p'$ of $d$ with
the given row. Their AP intersection would contain $C_d$, a
contradiction. The same argument precludes two rows choosing the
same $d$. Thus $b$ counts enough labels to pay these residuals at $K$
apiece.

**Exterior points.** Otherwise $P$ lies on the $1/j$ grid and contains
$C_j$. Extend $C_j$ on both sides within $P$ without skipping any grid
point. At least $r_A$ points of $P$ lie outside this AP. Select exactly
$r_A$ such points. For each selected $z$, take a divisor chain from its
reduced denominator to $j$, multiplying by one prime at each step.
The grid from $0,1$ to $z$ is complete in $P$ at the start and
incomplete at the end. Assign $z$ to the first failing edge
$q\to pq$ and its side (left or right). Then $pq\in D$.

For fixed edge and side, only one row can receive assignments. If
two did, they would share $C_{pq}$ and the nearer of the two assigned
points, since both $1/q$ grids extend to their selected points.
The AP intersection would complete the $1/(pq)$ grid to the nearer
point, contradicting its assignment.

Fix $q$ and one side. Let $L$ be the largest number assigned to any
one outgoing edge on this side, or zero. At most $t_qL$ points
are charged and $L\le K$. A row attaining $L>0$ has at least $L$
distinct points on the exterior $1/q$ grid, with its prefix filled
up to the farthest one. This costs at least $F_q(L)$ points in $W$
of reduced denominator exactly $q$. These costs are disjoint across
$q$ and sides, and disjoint from the $I$ central points.

The two side lengths at $q$ sum to at most $B_q$ because the original
spacing is $g/q$. For an upper bound one may increase the lengths to
sum to $B_q$ while keeping both at most $K$. Each extra unit adds
$t_q\ge 1$ to the charge and at most one to the lower bound on $|W|$,
even after taking the maximum with $v-K+1$. The least possible
prefix cost at this sum is $M_q$. Combining the residuals with the
private-point bound proves the claim.

## Integer checks

Run `python -B bonus.py` in this directory. The function
`table(n, v=2)[K][g]` evaluates the formula for $2\le n\le805$ and
$1\le K\le12$. Index zero is unused. It visits divisors in increasing
order. It can always omit the current divisor, and can include it
exactly when all immediate predecessors were included. This visits
each downset once. An independent calculation removed maximal divisors
in descending order and maximized over both sign lengths directly.
The numbers below are maxima of the proved upper bounds over the
possible gaps, with $v=2$. They need not be attained by any family.

| $n$ | Downsets across all gaps | Maxima in order $K=1,\ldots,12$ |
|---:|---:|:---|
| 100 | 811 | -2, 3, 11, 19, 22, 30, 32, 37, 41, 45, 45, 50 |
| 300 | 4,468 | -2, 5, 20, 40, 57, 80, 88, 106, 120, 138, 142, 156 |
| 500 | 10,736 | -2, 7, 28, 51, 74, 108, 121, 145, 164, 186, 195, 220 |
| 805 | 24,850 | -2, 7, 32, 59, 88, 128, 147, 180, 207, 242, 259, 291 |

For an ordered list of $s$ distinct partners of one fixed point, the
sum of bonuses is bounded by the largest $s$ entries of two copies
of the gap table. Each gap occurs at most twice. If the preceding
forbidden points give ground sizes at most $w,w-1,\ldots,w-s+1$,
their total contribution before bonuses is at most
$sw-\binom{s}{2}$. These bounds apply to actual buckets, with no
assumption that a nonempty family exists in each one.
