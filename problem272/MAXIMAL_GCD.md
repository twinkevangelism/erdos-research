# Arbitrary rooted members with aligned progression avoiders

**Theorem for review.** Let $n\ge14$. Let $\mathcal F$ be a family of
distinct subsets of $[n]$ with empty total intersection, in which any
two different members meet in a nonempty arithmetic progression (AP).
One and two terms count as APs. Suppose some point $c$ has the property
that every member missing $c$ is an AP whose step divides the difference
between $c$ and its first point. Then
$$
|\mathcal F|\le H(n)=1+\binom n2.
$$

This removes the private transversal assumption from [ALIGNED](ALIGNED.md).
Members containing $c$ are arbitrary. The proof uses integer inequalities
checked by [maximal_gcd.cpp](maximal_gcd.cpp). It leaves open the case of
general avoiders, including mixtures of aligned and unaligned APs.

We may assume at least two members, hence no empty sets or singletons.
Translate $c$ to zero. Members through zero are rooted, and the other
members are avoiders. There is at least one avoider. All avoiders lie
on the same side of zero by alignment and pairwise intersection.
Reflect to put them on the positive side and denote the ground interval
by $[-A,B]$. Let $D$ be the set of avoider steps, $P=\max D$, and $k$
the least size of an avoider. If $P=1$, the avoiders are pairwise
intersecting intervals, so [INTERVAL](INTERVAL.md) applies. Assume
$P\ge2$. The number $v$ of rooted pairs satisfies
$$
v\le k\le\lfloor B/P\rfloor,
$$
since the other point of each rooted pair belongs to every avoider.

## Taking the largest defective gcd

For a rooted member and two distinct nonzero offsets $x,y$ in it, their
hull is the progression spanning $0,x,y$ with step $\gcd(|x|,|y|)$.
Every AP containing these three points contains this hull. Call the pair
defective if the member omits some point of the hull. A defective pair
is private among all rooted members by the intersection condition.
Every non-AP has such a pair by [STAR](STAR.md).

Assign each rooted non-AP to the **largest gcd of any of its defective
pairs**. At step $d$, put $a=\lfloor A/d\rfloor$, $b=\lfloor B/d\rfloor$,
$N=a+b$, and restrict each assigned row to the multiples of $d$, then
divide by $d$. Every resulting trace $T$ has a defect, and **all** its
defects are primitive, meaning the two offsets are coprime. Indeed a
defect in this trace with gcd $s$ is a defect of gcd $ds$ in the original.
Two such traces meet in an AP since an AP restricted to multiples of $d$
remains an AP or is empty, and they contain zero. In particular no two
traces agree. Each meets every step-$d$ avoider, now an interval.

Let $K$ count primitive pairs of nonzero points in $[-a,b]$. A pair is
bad if adjoining zero does not give a three-term AP. All defective pairs
are bad. Define the local excess to be the sum of

* the number of assigned non-APs,
* the number of rooted APs of step $d$ and size at least three, and
* the number of step-$d$ avoiders,

minus $K$. Write this excess as $E_d$. Since the $K$ sum to
$\binom{n-1}2$, our goal is $v+\sum_d E_d\le n$.

The first two classes alone have total at most $K$. Indeed, a rooted
triple uses its own pair and each assigned non-AP can use a private
primitive defect. Rooted APs of size at least four use covered primitive
bad pairs by [STAR](STAR.md), with possible unit excess only if
$a,b\ge2$. In that case the primitive good pair $\{-2,-1\}$ is free,
since its rooted triple misses all avoiders. Hence $E_d\le0$ off $D$.
The good pairs $\{-1,1\},\{1,2\}$ are separate savings if present on the
ground interval and their rooted triples cannot meet all avoiders.

## Few exceptional traces

Let $Y$ be any set of positive points meeting every trace at this step.
Group traces with no defective pair incident to $Y$ by their smallest
hit $y$. The same argument applies to any subcollection in which the
smallest hit $y$ has no incident defect, even if a later hit has one.

We specialize the labels of [OVERLAP](OVERLAP.md). Every pair through
$y$ in the trace has its hull filled. Put
$C_j=\{0,y/j,\ldots,y\}$ in steps of $y/j$, and let $J$ consist of the
positive integers $j$ with $C_j\subseteq T$. This is a divisor-closed
set of divisors of $y$. The reduced denominator of $z/y$ belongs to
$J$ for each point $z$ of the trace by the hull through $y,z$.
Write $j_*=\operatorname{lcm}(J)$.

* If $j_*\notin J$, let $f$ be its smallest divisor outside $J$.
  There are at least two prime factors, since each prime power dividing
  $j_*$ divides a member of $J$. For the smallest prime factor $p$ and
  any other prime factor $q$, both $C_{f/p},C_{f/q}$ are present. Their
  first positive points are $p y/f,q y/f$. If their hull is full,
  the point $y/f$ belongs to the trace and the filled hull with $y$
  supplies $C_f$, impossible. Thus these first points form a defect
  and primitivity forces $y=f$. Consequently $y$ is the first multiple
  of $p$ in $Y$, and $pq\mid y$ for some prime $q>p$. There is at most
  one trace per $p$, since $y$ is determined, all proper divisors of $y=f$ are
  available in both traces, and their intersection contains $0,p,q,y$ and must fill $C_y$.
* Otherwise the trace lies on the grid $C_{j_*}$ extended in both
  directions and contains $C_{j_*}$. Some extreme $z<0$ or $z>y$
  lies beyond a gap on this grid. Start at the reduced denominator
  of $z/y$ and multiply by primes one at a time up to $j_*$. The grid
  through $0,y$ extended to $z$ is full at the start. At the first
  failure let the new spacing be $h$ and the preceding spacing $ph$.
  The pair $\{h,z\}$ is defective of gcd $h$, so $h=1$. Hence $y$ is
  the first point of $Y$, $p\mid y$, and the trace contains $[0,y]$
  and all multiples of $p$ out to $z$. There is at most one trace per
  $p$ and side. Two would share $[0,y]$ and the nearer extreme, forcing
  the nearer gap to be filled. A negative extension needs $a\ge p$ and
  a positive one needs $b\ge y+p$.

## Local estimate at an active step

Fix $d\in D$. Let $L$ be the greatest left endpoint and $R$ the least
right endpoint of its scaled avoiders. They have common interval
$[L,R]$. Every rooted AP counted at this step has the form $[-i,j]$
with $j\ge L$. Let $t$ be the largest attained $j$, using $L-1$ if
there are none.

There are two rectangles of possible APs. Allow $1\le u\le L$,
$R\le w\le b$ for avoiders $[u,w]$, including a possible singleton
cell. For rooted APs use $0\le i\le a$, $L\le j\le t$, excluding
$[0,1]$. Their combined count is
$$
C=L(b-R+1)+(a+1)(t-L+1)-[L=1,\ t\ge1].
$$
We now fit traces into missing cells or explicitly bounded extra sets.

1. If a defect touches $[L,R]$, choose one and write it $x<y$.
   For $y\le t$ it must have $x<0$, since the rooted AP attaining $t$
   contains all positive points through $t$. Use the missing rooted
   cell $[x,y]$, absent by privacy. Otherwise count it in $Q$, the
   number of primitive bad pairs touching $[L,R]$ with $y>t$.
2. Failing that, if there is a defect $1\le x<L\le R<y$, choose one
   of least gap. If no avoider is strictly inside $[x,y]$, use the
   missing cell $[x+1,y-1]$. Otherwise use $[x,y]$ itself. Indeed if
   $[x,y]$ were an avoider, the trace would meet it in an AP from $x$
   to $y$ with an interior point. Its step is coprime to $x$ because
   $\gcd(x,y)=1$. Every consecutive pair is therefore primitive and
   defective. For step greater than one it spans a gap, and for step
   one the missing point of $[0,y]$ must precede $x$. If this AP touches
   the core, this contradicts the first test. Otherwise consecutive terms
   cross the core with a smaller gap. The assignments are injective by
   privacy, including across the two rules since a cell used by the
   second contains an actual avoider strictly inside.
3. For the remaining traces take $y$ least with $y\ge L$, which exists
   by meeting the interval starting at $L$. If it has an incident defect,
   then $y>R$. Let $x$ be the smallest positive trace point. Meeting
   the interval ending at $R$ gives $x<L$. Its pair with every point
   above $R$ has a filled hull by the second test, so $x$ divides each
   such point by minimality. Also $x\ge2$, since $x=1$ fills the core.
   Hence the defect at $y$ must be with a negative point $z$.
   The pair $z,x$ is primitive since $x\mid y$, and defective since
   $1$ is absent. If $y\le t$, use the missing cell $[z,y]$ as in
   step 1. Otherwise the number of such traces is bounded by the
   smaller of two counts of primitive bad pairs with $z<0$, namely
   $S$ for the other point in $[1,L-1]$ and $T'$ for the other point
   above $\max(R,t)$. This uses privacy separately for the two counts.
4. The remaining $y$ has no incident defect. Apply the label argument
   with $Y=[L,b]$. A positive extension is impossible. It would have
   $y=L\ge2$ and the defect $\{1,z\}$ touching or crossing the core,
   already handled. Thus the label allowance is
   $$
   e(L)=\omega(L)+
   \#\{p\text{ prime}:\ pq\mid p\lceil L/p\rceil
                      \text{ for some prime }q>p\},
   $$
   where $\omega$ counts distinct prime factors.

It follows that
$$
E_d\le C+Q+\min(S,T')+e(L)-K. \tag{1}
$$

## Bounding (1) by 15

Write $\ell=L-1$, $r=b-R$. We use the primitive-pair sieves in
[ALIGNED](ALIGNED.md) and [STAR](STAR.md). In particular
$\sum_{p\ \mathrm{prime}}p^{-2}<23/50$.
We have $\omega(L)\le\sqrt L$, since a product of $j$ distinct primes
is at least $j^2$ by induction from $j=1,2$. Every prime counted by
the second term in $e(L)$ satisfies $p(p+1)\le L+p-1$, hence
$p^2<L$. Thus $e(L)\le2\sqrt L$.

**When $t<R$**, take the three blocks
$[-a,-1],[1,t],[R+1,b]$ of total size $m=a+t+r$.
The number of primitive pairs in their union is at least
$$
K_0=\binom m2-\sum_{p\ \mathrm{prime},\,p\le m}
\binom{\lfloor a/p\rfloor+\lfloor t/p\rfloor+\lceil r/p\rceil}2.
$$
Indeed any prime dividing two points is at most $m$, by their
magnitudes in the first two blocks or their difference in the last.
A pair $x<y$ in this union counted by $Q$ must have $L\le x\le t$
and $R<y\le b$, since $y>t$ and one point belongs to $[L,R]$.
Thus $K-Q\ge K_0-(t-\ell)r$. Including this overlap allowance
and using $\min(S,T')\le a\min(\ell,r)$, the quadratic terms of
$C+(t-\ell)r+\min(S,T')$ are at most
$$
\ell r+(t-\ell)r+a(t-\ell)+a\min(\ell,r)
\le t(r+a)\le m^2/4.
$$
The remaining terms are at most $m+1$. Replacing the sum of floors
and ceiling in $K_0$ by $\lceil m/p\rceil$ gives the weaker lower
bound $0.27m^2-m(1+\log m)/2$, by expanding the binomial and using
$\sum_{p\le m}1/p\le\log m$. For $m\ge500$ this exceeds
$m^2/4+m+1+2\sqrt{m+1}$, by dividing by $m^2$ and checking 500.
For $m<500$ the routine **sieve** uses the ceiling bound and the
largest $e(L)$ with $L\le m+1$. Positive excess requires $m\le61$.
There it checks $C+(t-\ell)r+a\min(\ell,r)+e(L)-K_0\le15$ over all splits.

**When $t\ge R$**, put $z=R-L+1$ and $w=b-t$, so $0\le w\le r$.
Now $Q\le zw$ and $\min(S,T')\le a\min(\ell,w)$. The quadratic
terms of the resulting bound for $C+Q+\min(S,T')$ are
$$
\ell r+a(z+r-w)+zw+a\min(\ell,w).
$$
For $w\le\ell$ this is at most $(\ell+a)(r+z)$. On $[\ell,r]$
when nonempty it is affine, with value $(\ell+z)(r+a)$ at $r$.
Both products are at most $N^2/4$. The remaining terms are at most
$2N+1$. For $N\ge100$, [STAR](STAR.md) gives
$K\ge0.27N^2+N/4$, greater than $N^2/4+2N+1+2\sqrt N$.
For smaller $N$ the routine **local** checks (1) directly.

Consequently $E_d\le15$ on $D$. For $N\le152$ the same routine
tabulates the maximum of zero and (1) at fixed $a,b$ with $R\ge p$
for later use. The cutoff arguments allow omission of tuples with
$t<R,\ m>61$ or $t\ge R,\ N>100$.

## Summation and finite refinements

The first bound is $v+\sum E_d\le k+15P$. Comparing with $B+1$, one has
$k+15P\le kP+1$ exactly when $(k-15)(P-1)\ge14$.
For $n\ge500$ and $k\ge16$, if $P\ge15$ this holds, and if
$2\le P\le14$ use $k\le(n-1)/2$ and $15P\le210$ instead.

For a second bound, [pair-degree](pair-degree.md) applied to a shortest
avoider bounds all non-APs by
$\binom{n-1}2-\binom{n-1-k}2$. The [global AP count](STRADDLING.md)
is at most
$$
A(n)=n-1+\sum_{2d<n}
\left(\left\lfloor(\lfloor(n-1)/d\rfloor+2)^2/4\right\rfloor-3\right)
\le5n^2/12+n(\log n+3).
$$
For $n\ge500$ and $k\le15$, even $15n+A(n)\le H(n)$ by checking
500 after dividing by $n^2$. This proves the tail.

For $14\le n<500$ enumerate $A,B,P$ with $A+B=n-1$ and
$2\le P\le B/2$. Apply the first and second bounds with
$k$ replaced by $\lfloor B/P\rfloor$. For a further AP bound exclude
the $v$ rooted pairs and count APs per step. Every AP on the scaled
$d$-line must reach at least $p=P/\gcd(P,d)$ by meeting a step-$P$
avoider. At an inactive step this permits at most
$(a+1)(b-p+1)-[p=1]$ rooted APs if $p\le b$, zero otherwise.
For $d\le P$ also allow the active case. For each $1\le L<b$
put $h=\max(L,p)$, so $R\ge h$. The two rectangles contain at most
$$
(L+a+1)(b-h+1)-[h=1]-[L=h]
$$
actual APs after excluding $[0,1]$ and a possible singleton. Take
the maximum per step and use the same non-AP count. The remaining
cases have $n-1\le152$ and we sum the tabulated local bounds over
$d\le P$ with $p\le b$. These tests leave 358 triples.

### Active steps and actual shortest length

For the remaining triples enumerate the subsets $D\subseteq[1,P]$
containing $P$, put $l=\operatorname{lcm}(D)$ and now use
$p=\max_{j\in D}j/\gcd(j,d)$ at each step $d$. Every AP counted on
this line has to meet a positive multiple of each $j/\gcd(j,d)$.
Each rooted pair ends in a multiple of $l$, so $v\le\lfloor B/l\rfloor$.
Repeat the local sum on $D$ and enumerate remaining $k,v$ using
$2\le k\le\lfloor B/P\rfloor$ and $0\le v\le\min(k,\lfloor B/l\rfloor)$.

The routine **refined** computes both an AP and an excess bound.
If necessary repeat with every possible shortest avoider
$J=j_0[u_0,u_0+k-1]$ for $j_0\in D$. In scaled units use $W$ for
its points on the $d$-line, or use $[1,b]$ before fixing $J$.
At active steps $W$ must be nonempty.

* At inactive steps use the rooted AP bound above and the nonpositive
  excess, subtracting one for each available good pair $\{-1,1\}$
  when $p>1$ and $\{1,2\}$ when $p>2$.
* At active steps try $L\le b-k+1$, $R\ge\max(L,p,k)$. The core
  contains at least $v$ multiples of $l/d$. The interval starting at
  $L$ must reach a multiple of every $j/\gcd(j,d)$ and meet $W$.
  The one ending at $R$ must meet $W$ too. When $d=j_0$ the core
  lies in the scaled $J$. Count as $I$ all intervals in the avoider
  rectangle of length at least $k$ meeting $W$ and each required grid.
  For a fixed left endpoint these conditions just raise the minimum
  right endpoint. A rooted cell must reach $h=\max(L,p,\min W)$.
  Try $t=L-1$ or $h\le t\le b$. The AP bound at these parameters is
  $U=I+(a+1)\max(0,t-h+1)-[h=1,\ t\ge1]$.
* Bound the excess by the minimum of (1), $I$, and $U+M-K$, where
  $M$ bounds the assigned non-AP traces. Initially count all primitive
  bad pairs. If $t\ge L$, remove the positive pairs with both endpoints
  at most $t$, covered by the rooted AP attaining $t$. If $t=L-1$
  there is no such removal.
* For every $j\in D$ divisible by $d$, every assigned trace meets the
  set $Y$ of positive multiples of $j/d$ through $b$. Also try $Y=W$
  when $d\mid j_0$ and $J$ was fixed. The routine **incident** bounds
  $M$ by counting only the remaining pairs touching $Y$, plus the
  exceptional labels proved above. For each prime $p'$ the central
  label requires a first multiple of $p'$ in $Y$ divisible by $p'q$
  for some prime $q>p'$. The extension labels require $p'\mid\min Y$,
  with the respective side conditions. Take the smallest bound.

Maximize the AP and excess estimates separately per step. If their
sums are $U_*$ and $E_*$, the final test is
$$
v+\min\left(E_*,U_*-\binom{n-1-k}2\right)\le n.
$$
All tests are upper bounds. No coexistence of parameter choices across
different steps is assumed.

## Reproduction

Run in this directory with a C++20 compiler.

~~~sh
g++ -std=c++20 -O3 -Wall -Wextra -D_GLIBCXX_ASSERTIONS maximal_gcd.cpp -o maximal_gcd
./maximal_gcd
~~~

The checked run returned

~~~text
Maximum three-block bound 15
Local tuples 219121020
Global triples 10199277, refined 358, masks 34438, detailed 1875, explicit J 114
~~~

These checks establish the indicated finite inequalities. No Lean
verification of this theorem is claimed. A deterministic single-thread
repeat with GCC 16.2.0 took about four seconds excluding compilation.
