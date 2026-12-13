# AP counts, covered triples and interval zones

This is an integer upper-bound calculation for the no-common-point search.
It is a component of a proof. It does not exclude a counterexample on
its own. The argument below is written for review. Related counting
arguments are Li Xiang's [intrinsic triples](https://github.com/lixiang90/Erdos272/blob/e73774037872e5668a87099153c070d812d2c9f9/formal/Erdos272/Resources/IntrinsicTriples208.lean)
and the [interval count in this project](../../STRADDLING.md).
Here the step classes share a partition based on the Chinese remainder
theorem (CRT), and missing endpoint cells can be handled explicitly.

## Interface

Suppose distinct subsets of $[n]$ intersect pairwise in nonempty arithmetic
progressions. Every progression in the family has at least $v\ge2$ points.
A singleton would force a common point, so this hypothesis is suitable
for the intended branch. Let $A$ count AP members, including pairs.
Let $T$ count the sum over all members of their numbers of triples
contained in no AP inside that member. Let $Z(x)$ be the union of all
step-one members containing $x$, empty if there are none. Put
$W=\sum_x |Z(x)|$. If one instead gives an unoccupied site a singleton
zone, the bound still applies. Write $w$ for the **span of the union**
of step-one members, i.e. greatest endpoint minus least endpoint. Use
$w=0$ when there is no such member. This can differ from the length
or span of the longest individual interval.

For nonnegative integer prices $h,p,z$, `apfast.responses(n,v,h,p,z,tight=True)[w]`
bounds
$$
 h A + p T + z (n^2-W)
$$
from above. `response(n,v,w,h,p,z,tight=True)` gives the same single entry.
`best(n,v,h,p,z,lo=0,hi=None,tight=True)` returns the largest entry
and its first index in an inclusive span range. By default the upper
endpoint is $n-1$. The numerical limit is $n\le805$. Values $0<w<v-1$
are infeasible and receive the absent-interval bound. Rational prices
can be scaled by a common denominator. Use the same scale on the target
and every other proof term. The tests work with ordinary Python integers.

## Disjoint resources

A triple contributing to $T$ cannot occur in another member. The
intersection would otherwise be an AP covering it in the first member.
Thus $T$ is bounded by the number of triples left after charging some
disjoint sets of triples covered by AP members. With `tight=True`
reserve every three-term AP first. These can never contribute to $T$.
There are $\lfloor(n-1)^2/4\rfloor$ of them by summing $n-2d$ over
positive integer steps $d\le(n-1)/2$. The default mode skips this
reservation. Throughout, $\epsilon$ denotes 1 in tight mode and 0 otherwise.

All step-$d$ members lie on one residue line modulo $d$ and contain a
common site, since pairwise intersecting intervals on that line have a
common point. Write the maximal left and right extents from that point
as $a,b$ in step units, so the support spans $s=a+b$ steps. Coordinates
are relative to that point. Set $j=v-1$. In the rectangle of potential
members $[-i,r]$, $0\le i\le a,\ 0\le r\le b$, the admissible spans
are $i+r\ge j$. All endpoint pairs on either closed side are covered
because each extreme is attained. For a strict cross pair $i,r>0$
of span $k=i+r$, the corresponding cell, when present, covers every
triple between those endpoints on the line. It suffices to allow
a saving for each omitted cell, even though a larger interval could
cover its endpoints anyway.

There are $t_k=\min(k-1,a,b,s+1-k)$ strict cross pairs at span $k$.
If the cost of leaving a pair covered is at most $c_k$, then compared
to full coverage and all admissible cells the possible saving is at most
$$
 R(s)=\sum_{k=1}^s t_k [c_k-h\,{\bf1}_{k\ge j}]_+ .
$$
For each fixed $s$ the maximum of the cell price plus allowed savings
is attained in this relaxation at $a=\lfloor s/2\rfloor,b=s-a$.
Indeed moving from $a+1<b$ to $a+1,b-1$ increases $t_k$ by
one for $a+2\le k\le b$. The price of admissible side cells loses
at most $h$ and can lose it only if $j$ lies in that very range.
The extra admissible cross cell of span $j$ then covers the loss.
All allowed savings are nonnegative. At balance the number of
admissible cells for $s\ge j$ is
$$
 Q(s)=(a+1)(b+1)-\binom{j+1}2+
 \binom{\max(0,j-a)}2+\binom{\max(0,j-b)}2 .
$$
For $s<j$ use zero. At balance, $t_k=\min(k-1,(s+1-k)_+)$, so
$R(s)-R(s-1)$ is a prefix-sum difference over
$\lfloor(s+1)/2\rfloor<k\le s$. This is a linear-time evaluation
for all spans.

A tighter release applies for $2\le k<j$ with $j\ge3$. When
$s\ge2(j+k-3)-1$, the longer side admits extending every short
cross pair of span $k$ by $j-2$ sites on that side. The resulting
cell has span $l=k+j-2\ge j$ and is admissible. Different extended
pairs give different cells, including across $k$. A short pair can
save any coverage only if this longer cell is missing as well.
If $h\ge c_k+c_l$ such a joint omission cannot have positive net
saving. One may therefore zero the short-pair saving before balancing.
The long-cell saving in the formula is already zero. The same side
loss argument applies. At balance exactly $k-1$ short cross pairs
are removed at the threshold and all larger spans. The implementation
uses a running sum of these corrections in tight mode.

## Step one

For $w>0$ the baseline full support charges
$\binom{w+1}{3}-\epsilon\lfloor w^2/4\rfloor$ triples and $(w+1)^2$
ordered zone pairs, including each diagonal. A cross pair of span $k$
can lose at most the cost
$$
 c_k=p(k-1-\epsilon{\bf1}_{2\mid k})+2z .
$$
There is only one possible midpoint. The unit contribution is therefore
at most $hQ(w)$ minus these two full costs at their prices plus $R(w)$.
For $w=0$ the contribution is zero. Only triples **inside this support**
are ever charged at step one. The function `frontier` gives relaxed
cell, triple and zone counts for this part in default mode, without the
other step classes or constant terms.

## Larger steps and the CRT partition

For a triple $x<y<t$ let $g=\gcd(y-x,t-x)$. A primitive charge at step
$d\ge2$ uses triples of gcd $d$ on its line. For span $k$ in step units
there are $f(k)=\varphi(k)$ primitive middle indices when $k\ge2$,
except $f(2)=0$ in tight mode. Put $f(1)=0$. Define
$$
 P(s)=\sum_{k=2}^s (s+1-k)f(k).
$$
A full support of span $s$ on this line costs $P(s)$ triples.
For a missing pair use $c_k=p f(k)$. Overlap with the unit support
costs at most $P(\lfloor w/d\rfloor)$ in total, so give this amount
back at price $p$.

There is a simultaneous strengthening. By pairwise intersection, the
residues of all active steps agree modulo their pairwise gcds. They
are the residues of one integer $C$ by the generalized CRT. For
example for each prime choose the largest prime power dividing an
active step and its forced residue, then apply CRT to those coprime
powers. Assign a triple on a step-$d$ line to step $d$ if
$$
 \gcd(x-C,g)=d .
$$
This charge is disjoint for all $d$ and includes every primitive
charge on the line. In counting, $C$ need never be found. If
$g=dq$, with $q\ge2$, the starting index on the step-$d$ line must
belong to one of the $\varphi(q)$ reduced residue classes relative to
$C$ in step units. Write $s+1=bq+r$ with $0\le r<q$. The $q$ classes
contain $b$ or $b+1$ sites each. The charge in a class of $b$ sites
is $P(b-1)$, since the triple is primitive on that subline. Hence
for each $2\le q\le s/2$ add to $P(s)$ the quantity
$$
 \varphi(q)P(b-1)+u[P(b)-P(b-1)] .
$$
Use $u=\max(0,r+\varphi(q)-q)$ for the lower bound $L(s)$, and
$u=\min(r,\varphi(q))$ for the upper bound $H(s)$. Even when removing
three-term APs, the number of reduced classes at $q=2$ is still one.
For missing endpoints use the conservative
$c_k=p(k-1-\epsilon{\bf1}_{2\mid k})$. The covered-cost lower bound
is based on $L(s)$, with an overlap allowance of $H(\lfloor w/d\rfloor)$.
The overlap allowance holds for shorter sublines too, by embedding
them into a consecutive subline of the stated length before using the
universal upper bound.

For each $d$ put $S=\lfloor(n-1)/d\rfloor$. Steps with $S<j$ are absent.
For all other steps use the smaller of $hQ(S)$ and
$$
 \max_{j\le s\le S}[hQ(s)-pL(s)+R(s)] + p H(\lfloor w/d\rfloor)
$$
and the primitive analogue, finally taking the maximum with zero
for possible absence. This minimum is sound since the full charge
contains the primitive charge at each step. `crt=False` omits the
enhanced charge. The larger-step charges outside the unit support,
the charged unit triples and any global reservation are disjoint.
Adding all contributions to
$p[\binom n3-\epsilon\lfloor(n-1)^2/4\rfloor]+zn^2$ proves the bound.

## Conditioning on the number of missing unit intervals

`conditioned(n,v,h,w,Hlo,Hhi)` returns an upper bound on $h A+T$.
It uses $p=1,z=0$, CRT, and the global three-term reservation. Here
$H=Q(w)-I$ is the difference between the balanced count of admissible
cells and the actual number $I$ of unit-step members, with
$H_{\rm lo}\le H\le H_{\rm hi}$. In the companion script this is
`limits.Q(w,v) - I`. If a mark calculation uses a missing count relative
to the **whole** balanced rectangle, remember to add the excluded
short cells when converting $H$ to that count. For no unit member
use $w=0$.

For fixed support, write $\kappa(k)=2\lfloor(k-1)/2\rfloor$. This is
the number of non-AP triples with those endpoints. The number of
actually omitted admissible cells in an unbalanced rectangle is at
most $H$. For any nonnegative integer $r$ the savings in covered
triples from these missing cells is bounded by $rH$ plus the sum of
$[\kappa(k)-r]_+$ for all admissible strict cross pairs. Also include
the short-cross savings, applying the short-pair extension rule above
with $r$ in place of $h$. For each extension used, its long cell, if
present, already covers the short pair. If missing, the allowance
$r$ for that long cell pays for both. Balancing the sides can only
increase all remaining nonnegative cross counts. Thus with the global
and larger-step terms denoted by $C(w)$ the upper bound is
$
 C(w)+h Q(w)-\binom{w+1}{3}+\lfloor w^2/4\rfloor
 +R_r(w)+\max_{H_{\rm lo}\le H\le H_{\rm hi}}(r-h)H .
$
Here $R_r$ uses $\kappa(k)$ and the adjusted short terms. Any choice
of $r\ge0$ is sound. Disregarding short cells, the tight choice is
$h$ if the number of admissible cross pairs with cost above $h$ lies
inside the requested range. Otherwise take the marginal cost at the
nearest range endpoint, appending zeros when needed. For the zero-hole
case one can charge more than all joint costs. The short-injection
step can strengthen this bound further. This is an upper envelope,
not an assertion that the maximizing holes form a realizable family.

The balanced count at span $k$ equals $\min(i,w-i)$ for $i=w+1-k$.
The ordered list therefore has triangular partial counts and partial
weights given by sums of squares with a parity adjustment. `_tail`
uses these identities. The marginal uses an integer square root.
A single cached prefix array indexed by $(n,v,h)$ holds $C(w)$
for every $w$, followed by constant-many integer operations per
query. For the short-injection cutoff, the two costs at $k,k+j-2$
sum to $4\lfloor(k-1)/2\rfloor+j-2$ for even $j$ and $2k+j-5$
for odd $j$. Solving the joint price and available span tests gives
the cutoff in the implementation.

The conditioned tests compare tails and every marginal against sorted
raw pairs for $1\le w\le62$. They directly verify the unit term for
5,808 nonempty unit subfamilies with a designated common point through
order six, five integer prices and both singleton and widened hole
ranges. A local sample of 61,000 queries at $n=805$ took 0.699 seconds,
with checksum 13792454143498.

## Reuse and tests

The prefixes indexed by $S$ are shared by all steps. Each overlap
allowance changes only when $w$ reaches a multiple of $d$. A difference
array therefore computes every span in $O(n\log n)$ time per price
vector after small fixed tables are built. At fixed $n,v,w$, the true
maximum is a supremum of linear functions of the prices, hence convex.
Upper bounds at price vectors can be interpolated with nonnegative
barycentric weights using integer arithmetic. For blocks of orders one
can embed all families into the largest ground interval and use the
smallest valid $v$. Remember to lower-bound the target independently.
The cache key includes all prices and mode switches.

Run `python -B apfast.py` in this directory. One single-thread run with
Python 3.12.16 on Windows checked all 2, 16, 216, 5,760 and 133,472
pairwise intersecting AP subfamilies on 2 through 6 sites, respectively.
The check uses six price choices and both reservation modes with actual
uncovered triples as a relaxed pool. It includes the empty AP family.
Direct gcd enumeration checks CRT counts through width 32. The unit
calculation is compared to direct span sums through order 805.
One sample of 100 distinct tightened price vectors at order 805 took
0.696 seconds for the complete 805-span arrays, with sum of the 100
maxima equal to 22114871930. Timing is local, not a proof of speedup
for the full campaign. The tests check the implementation on bounded
examples. They do not mechanically verify the written argument or any
other part of the proof.
