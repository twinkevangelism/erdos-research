# Arbitrary rooted members with unaligned progression avoiders

**Theorem for review.** On $[n]$, $n\ge14$, let $\mathcal F$ consist of
distinct sets with empty total intersection such that two different
members always meet in a nonempty arithmetic progression (AP), allowing
one or two terms. Fix $c$. Assume every member missing $c$ is an AP
whose step **does not** divide the difference between $c$ and its first
term. Then $|\mathcal F|\le H(n)=1+\binom n2$.

This extends the location range in [STRADDLING](STRADDLING.md).
An avoider may lie entirely to one side. Together with
[MAXIMAL_GCD](MAXIMAL_GCD.md) it handles either uniform choice of
alignment, leaving the mixed case open. The proof uses
[unaligned.cpp](unaligned.cpp) for finite numerical inequalities.

## Reusing the modular count

Assume at least two members, so no empty sets or singletons. Translate
$c$ to zero in $[-a,b]$. Let $m=a+b=n-1$. Members through zero are
rooted, and the others form the nonempty set $G$ of avoiders. Fix a
shortest $J\in G$ of size $k$. All avoider steps lie in $[2,D]$ with
$D=\lfloor m/(k-1)\rfloor$, so $k\le(n+1)/2$.

Two estimates of [STRADDLING](STRADDLING.md) require only that the
avoiders have nonzero residue.

1. The global AP bound $A(n)$ there and the [pair matching](pair-degree.md)
   with $J$ give
   $$
   |\mathcal F|\le A(n)+\binom m2-\binom{m-k}2.
   $$
2. Choose a prime power dividing each avoider step but not its residue.
   Keep the smallest chosen power of each prime and take the two
   smallest remaining labels $p,q$, repeating the only one if necessary.
   The allowed step set $\mathcal D$ contains multiples of $p$ or $q$
   through $D$ and, if $p<q$, also multiples through $D$ of any prime
   power larger than $q$ coprime to $pq$. Each of $p,q$ has its own
   witness missing all multiples of that label. The minimum-gcd argument
   in STRADDLING thus supplies each rooted non-AP with a private defective
   pair whose gcd is divisible by neither label. The same restriction
   applies to rooted AP steps. With $s=\min(a,b)$ set
   $$
   L(d)=\binom{\lfloor a/d\rfloor+\lfloor b/d\rfloor}2+
               \lfloor s/(2d)\rfloor,\quad
   U=L(p)+[p<q](L(q)-L(pq)).
   $$
   The shifted starred bound gives the target whenever
   $$
   |G|\le n-k-\lfloor s/2\rfloor+U+V, \tag{1}
   $$
   where $V$ may be zero or the good-pair saving from STRADDLING.
   Specifically, put $g(d)=\lfloor s/d\rfloor+\lfloor a/(2d)\rfloor+
   \lfloor b/(2d)\rfloor$. The three forms of good pairs give
   $V=\max(0,g(1)-g(p)-[p<q](g(q)-g(pq))-3k)$, since each point
   of $J$ touches at most three such pairs.

The change is in bounding $|G|$. For each step its APs lie on a
single residue line and have a common term by interval intersection.
For a line of $w$ points the capacity for size at least $k$ is
$$
T(w-k+1)-T(\lfloor(w-1)/2\rfloor-k+1)
        -T(\lfloor w/2\rfloor-k+1),
$$
where $T(x)=x(x+1)/2$ for positive $x$ and zero otherwise. Subtract
the intervals missing the common term and use convexity to balance
the two sides. Sum these capacities over $\mathcal D$.

For $n\ge500$ the first bound suffices when $k\le n/16$ by
$A(n)\le5n^2/12+n(\log n+3)$, checking 500 after division by $n^2$.
Otherwise $D\le16$, since $k-1\ge(n-15)/16$. As in STRADDLING,
divide (1) by $n^2$, drop the nonnegative $n-k-\lfloor s/2\rfloor$
and $V$, and compare the sum over $\mathcal D$ of
$$
\min\left(\tfrac14(1/d+2/500)^2,\quad
          \tfrac12(1/d+3/500-1/16)^2\right)
$$
to
$$
\tfrac12(1/p-3/500)^2+
[p<q]\left(\tfrac12(1/q-3/500)^2-\tfrac1{2p^2q^2}\right).
$$
The first cost counts all intervals through a given point and the
second all intervals of length at least $k$, using $w\le n/d+1$.
For the saving, the number of nonzero multiples of $p$ lies between
$n/p-2$ and $n/p$, and likewise for $q,pq$. The routine **tail**
rounds the costs up and the savings down to units of $10^{-9}$.

For $14\le n<500$ the checker uses the first bound, then (1) with
$w=\lfloor m/d\rfloor+1$ and the rough savings of STRADDLING,
then (1) with exact $U$, the above $V$ and the nonzero-residue line
lengths from its refined test. The last two tests are symmetric in
$a,b$. The routine **refined** receives the smaller side first.

## Remaining finite cases

If all avoiders straddle zero, STRADDLING applies. Otherwise reflect
so some avoider is strictly positive. Every member has a positive
point. This condition is used below with no further reflection.
Enumerate each possible shortest $J$. Prefer a strictly positive one
if there is a choice. At a fixed step $d$, all APs are either rooted
or all on a single nonzero residue. The routine **testJ** takes the
larger of the following two counts.

* Count all rooted AP cells $d[-i,j]$ with $j\ge1$ meeting $J$.
  Equivalently subtract the rectangle missing $J$ on both sides.
  Rooted pairs are included.
* For every nonzero residue represented by $J$ take the maximum over
  common terms on its line. For each left endpoint the least right
  endpoint is determined by length at least $k$, reaching a positive
  point, meeting $J$ and containing that common term. All larger right
  endpoints work. Maximize over residues.

Add the pair-matching bound for non-APs from the first estimate above.
If necessary use the coupled bound below. When $k=2$ and neither
test suffices, split into the case with no other two-term avoider and
all choices of a second one. A second pair shares one point with $J$
and must itself be unaligned and have a positive term. When $J$ has
a negative term the second pair cannot be strictly positive by the
preference rule. In the first branch exclude all other two-term
avoiders. In the second require every counted AP to meet both pairs.
The coupled test retains these restrictions on the nonzero lines
only, which weakens its estimate safely.

## Coupling covered pairs to the rooted AP count

Call a pair of nonzero offsets bad if it fails to make an AP with zero.
As in [OVERLAP](OVERLAP.md), assign each rooted non-AP having a
defective pair touching $J$ one such pair. It is bad and private among
rooted members. Start the bound for this class with all pairs meeting
$J$ except good pairs, that is, except pairs $\{-u,u\},\{-2u,-u\}$
or $\{u,2u\}$ for positive $u$.

For rows with no such pair use the labels proved in OVERLAP.
Choose the positive orientation if a row meets a positive point
of $J$, reflecting otherwise. Let $y$ be its least positive hit in
these coordinates. For each possible grid spacing $h\mid y$ put
$d=y/h\ge2$ and skip it if a smaller positive multiple of $h$
is in the oriented $J$. The label count at this spacing is at most

* one per prime $p\mid h$ at most the smallest prime factor of $d$
  with $dp$ having two distinct prime factors, for the missing central
  grid of denominator $dp$, and
* for every prime $p\mid d$, one per side where the step-$ph$ grid
  can extend outside $[0,y]$, requiring space $ph$ on that side.

These are exactly the necessary conditions on the two label types
in OVERLAP. For each orientation the spacing determines the first
hit, and each label is injective there. The routine **labels** sums
the allowances, using the original sign of the hit to identify the
orientation.

For each step $d$ with rooted APs, take scaled maximum extents
$L,R$ of these APs. Complete the rectangle $[0,L]\times[1,R]$
using only cells meeting $J$. Subtract the count of primitive bad
pairs in the completed rectangle touching $J$ in original coordinates.
Indeed each such pair covered originally is unavailable as a private
defect. One-sided pairs are covered already by attainment of the
extents. Every newly covered mixed pair $\{-i,j\}$ provides a distinct
missing cell $(i,j)$, since the pair touches $J$ and $j\ge1$. Thus
completion can only increase the difference of APs minus covered
pairs. The full cell $(L,R)$ covers all pairs in the rectangle.
For distinct steps the subtracted pairs have different original gcds.

The routine **coupled** maximizes this difference over extents using
prefix sums and compares it at each step with the nonzero-residue
capacity from **testJ**, also allowing zero. The sum of these maxima
plus the starting bad-pair count and label allowances bounds the
whole family. This completes the finite tests.

## Reproduction

Run the [straddling checks](STRADDLING.md) and then, with GCC supporting
128-bit integer intermediates,

~~~sh
g++ -std=c++20 -O3 -Wall -Wextra -D_GLIBCXX_ASSERTIONS unaligned.cpp -o unaligned
./unaligned
~~~

The checked run returned

~~~text
tail label cases 48, minimum slack in billionths 1578125
Explicit J 712421, pair branches 518, coupled bounds 4827
~~~

The program exits unsuccessfully on an uncovered case or an explicit
test with $m\ge76$. These are checks of numerical inequalities, not
a Lean verification. A deterministic single-thread run with GCC 16.2.0
completed in about 12 seconds, excluding compilation.
