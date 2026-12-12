# Equality in the common-point bound

For every $n\ge5$, the description below gives **all** families with a common
point attaining
$$
B(n)=1+\binom n2+\left\lfloor\frac{n-1}{4}\right\rfloor.
$$
The members are distinct subsets of $[n]$, and every two distinct members
must intersect in a nonempty arithmetic progression (AP). We count families
on the labelled interval. The result uses the common-point bound and the
rectangle estimate proved in [STAR.md](STAR.md). It makes no assumption
about nonstarred maxima.

In particular there are five such families on 13 points and ten on
14 points. At either order they are all the unrestricted maximizers once
the separate strict upper bound on families without a common point holds.

Albayrak's [v3, Theorem 1.1 and Corollary 4.2](https://zenodo.org/records/24899950)
already give the centre, pair accounting and full squares of radii 2, 4 and 6.
His [v4.1, Theorem 5.2(1)](https://zenodo.org/records/25113895) gives the
three possible local shapes with a single missing hull. We supply the
arguments here and investigate the compatibility between steps, the
optional extra step, sufficiency and the resulting count. Cambie previously
reported the count of five at 13 in the [problem discussion](https://www.erdosproblems.com/forum/thread/272).
We make no claim of priority.

## How to generate every family

Put $k=\lfloor(n-1)/4\rfloor$. Choose a common point $m$ with at least
$2k$ ground points on each side. Translate $m$ to zero and write
$I=[-L,R]$ for the translated integer interval, with
$L=m-1$, $R=n-m$ and $D=\min(L,R)$.

For every $1\le d\le k$, choose a radius $h_d$ from $\{2,4,6\}$ subject to
$$
d h_d\le D,\qquad h_d=6\ \Longrightarrow\ h_{2d}\ge4.
$$
Whenever a doubled index is needed here or below it lies in $[1,k]$,
since $D\le2k+1$. Include all the sets
$$
d[-l,r]=\{id:-l\le i\le r\},\qquad
0\le l,r\le h_d,\quad l+r\ge3 .
$$

Next, choose any subset of the following optional sets. All choices are independent.

| Optional set | When available |
| --- | --- |
| $\{-t,0,t,2t\}$ | $\lvert t\rvert=k+1$ and $2t\in I$ |
| $\{0,a,2a,4a\}$ | $d=\lvert a\rvert\le k$, $a\ne0$, $h_d=2$ and $4a\in I$ |
| $\{0,a,2a,3a,4a,6a\}$ | $d=\lvert a\rvert\le k$, $a\ne0$, $h_d=4$ and $h_{2d}\ge4$ |

Finish by adding $\{0\}$, all pairs through zero, and every triple through
zero except non-AP triples already contained in a larger chosen member.
Translate back by adding $m$. Each optional set replaces exactly one triple.

For $n=13$ the only centre is $7$. For $n=14$ the centres are $7,8$.
In both cases $k=3$, $h_2=h_3=2$, and $h_1$ is two or four. Radius two
allows two independent choices $a=1,-1$ in the second row, hence four
families. Radius four gives one more. The other optional sets do not fit.

## Why the large progressions are forced

Use the notation of [STAR.md](STAR.md). A pair of distinct nonzero offsets
is bad if adjoining zero does not give a three-term AP. Write $Z$ for the
members of size at least four, $K$ for their covered bad pairs and
$K_{\rm AP}$ for those covered by AP members of $Z$. Here $K,K_{\rm AP}$
denote sets.

Equality requires $D\ge2k$ by the fixed-centre bound, so $D\le2k+1$
and $\max(L,R)\le2k+3$. The triple count gives
$$
|\mathcal F|\le1+\binom n2+|Z|-|K|.
$$
The private pairs of non-AP members and the primitive pairs charged to
AP members give
$$
|Z|-|K|\le\sum_d(|S_d|-P_d)\le k ,
$$
where $S_d$ indexes the large AP members of step $d$, and $P_d$ counts
the bad pairs they cover whose offset gcd is exactly $d$. Thus every
inequality is tight. All allowed small sets must occur. Every $d\le k$
must contribute one, and larger steps must contribute zero.

For a positive contribution, take the attained left and right extents
$u,v$ in units of $d$. Both must be at least two. The full rectangle
has positive excess only at $(2,2),(4,4),(6,6)$, each with excess one.
Indeed [the coprime estimate](STAR.md#counting-coprime-pairs) gives
excess at most
$$
1-D_0(u+v)-\big(\lfloor(u+v)^2/4\rfloor-uv\big)
$$
where $D_0$ is the function denoted by $D$ in that estimate. Its table
and strict tail bound leave only the following candidates, up to reflection.
The second row follows by subtracting the number of coprime pairs of
distinct nonzero offsets in $[-u,v]$ from $uv+u+v-2$.

| $(u,v)$ | $(2,2)$ | $(2,4)$ | $(3,3)$ | $(4,4)$ | $(4,6)$ | $(5,5)$ | $(5,7)$ | $(6,6)$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Excess | 1 | 0 | 0 | 1 | 0 | −4 | −7 | 1 |

The corner $(h,h)$ must already be present. Otherwise the injection
from newly covered mixed coprime bad pairs to newly added cells misses
that corner, since $\gcd(h,h)>1$. Completion would strictly increase the
excess. The corner covers every pair in the rectangle, so the absence of
any further cell would again make completion strictly increase the excess.
This proves the full-window rule.

For steps $d>k$ the shorter side allows at most one step and the longer
side at most two, since $2k+3<3(k+1)$ for $k\ge1$. Hence the only possible
large AP is the first optional set in the table. It contributes one set
and one bad pair $\{-t,2t\}$ of gcd $k+1$.

All of $K_{\rm AP}$ must be charged at the corresponding gcd, since private
pairs cannot be in $K_{\rm AP}$. In particular $h_d=6$ covers
$\{2d,6d\}$, requiring $h_{2d}\ge4$. Conversely this is sufficient.
For any bad pair in a step-$d$ window, write its gcd as $jd$. The
absolute values are distinct, since opposite offsets give a good pair.
Consequently $2j\le h_d$. At $j=2$ the required radius on the doubled step
is at most two for $h_d=4$ and at most three for $h_d=6$. At $j=3$ it is
at most two. The required steps all lie in $[1,k]$. This proves that the
stated constraints pay for every bad pair in the AP portion.

## Why there are only two kinds of nonprogression

For $x,y$ distinct and nonzero, the AP hull of $0,x,y$ consists of
multiples of $\gcd(|x|,|y|)$ between their extremes. Any AP containing
those three points must contain that hull. A set containing zero is an
AP if it contains the hull for every such pair of its points. Indeed,
choosing a nonzero point of least absolute value, the hull with each other
point forces divisibility by that least magnitude and fills the progression
to each extreme.

Take a non-AP $A\in Z$. The private-pair proof of [STAR.md](STAR.md)
produces a pair with missing hull. Tightness implies that the chosen
private pairs account for all of $K\setminus K_{\rm AP}$. None can occur
in another member. Therefore **exactly one pair** of $A$ has missing hull.
Every other bad pair in $A$ is covered by a large AP member, so intersecting
that member with $A$ supplies the hull.

Choose $a\in A\setminus\{0\}$ of least absolute value, reflecting temporarily
so $a>0$. The missing hull must involve $a$, by the least-magnitude argument
above. Denote the other point by $x$. Every point other than $0,a,x$
is a multiple of $a$ and brings all intermediate multiples with it.
None can be negative, since this would force $-a$ into $A$. A second
least-magnitude point $-a$ would force the exceptional pair to be
$\{-a,a\}$, which already has its hull. Thus
$$
A=\{0,a,2a,\ldots,ba\}\cup\{x\},\qquad b\ge2 .
$$
Here $b$ is the largest integer $j$ with $ja\in A\setminus\{x\}$.
There is at least one further point besides $0,a,x$, since $|A|\ge4$.

The hull for $2a,x$ lies in $A$, so $g=\gcd(2a,|x|)\ge a$ by minimality.
The only options are $a,2a$. The first would fill the missing hull, hence
$x=qa$ for an even integer $q$. If $q<0$, the hull for $2a,x$ contains
$-2a$, so $q=-2$. Both $\pm2a$ are then in the ground interval. The
mandatory radius-two window at step $a\le k$ would cover $a,x$, which
is impossible.

Now $q>0$. Missing the hull gives $q\ge b+2$, while the hull for $2a,x$
contains $(q-2)a$, so $q=b+2$. Each integer $2\le j\le q-2$ must share
a prime factor with $q$. Otherwise the hull for $ja,x$ fills the missing
point. This forces $q=4$ or $6$. To see this, write $q=2s$. For even
$s\ge4$, $s-1$ is coprime to $2s$ in the forbidden range. For odd
$s\ge5$, $s-2$ does the same.

Restore the original sign of $a$ and put $d=|a|$. Since
$4d\le2k+3$, we have $d\le k$. For $q=4$, the missing pair $a,4a$
requires $h_d=2$. For $q=6$, the bad pair $3a,4a$ must be covered at
its gcd $d$, while $a,6a$ must remain uncovered. Thus $h_d=4$. Likewise
$2a,6a$ must be covered at gcd $2d$, requiring $h_{2d}\ge4$. These are
exactly the remaining two optional rows.

## Why all choices work

The AP members have AP intersections through zero. In either non-AP option
the sole missing hull belongs to the pair $a,qa$. For $q=4$ the two
other pairs are good. For $q=6$ all pairs among $a,2a,3a,4a$ have their
hulls in that interval with zero, and the pairs joining $6a$ to
$2a,3a,4a$ have their hulls in the set. Every bad pair other than the
exceptional one is covered by a chosen AP at step $d$ or $2d$.

No chosen AP covers the exceptional pair. Its step would divide $d$.
Step $d$ has insufficient radius, and any proper divisor would require
radius at least $2q>6$. No other non-AP option contains that pair either.
If another option with signed increment $a'$ contained it, then $a=ja'$
for a positive integer $j$ and $qj\le6$, hence $j=1$. The two types
for the same $a$ have incompatible radius requirements.

In the intersection of any two large members every pair of nonzero
points therefore has its hull in both members. The hull criterion proves
that the intersection is an AP. The rule for triples then handles all
smaller members. Each non-AP option adds one set and just one new bad
pair. Thus $|Z|-|K|=k$, giving $B(n)$ members. The singleton identifies the
centre uniquely. The AP members recover each chosen radius, and the optional
sets are distinct, so the description has no repetitions.

## Counting by doubling chains

The classification gives a product formula for the number of labelled
common-point families of size $B(n)$. Write $n=4k+1+r$ with $0\le r\le3$.
Define
$$
s_0=1,\quad s_1=5,\qquad s_{j+2}=9s_{j+1}-16s_j,
\qquad
M_k=\prod_{\substack{1\le b\le k\\ b\ \mathrm{odd}}}
s_{\lfloor\log_2(k/b)\rfloor}.
$$
The required number is $M_k$ times the entry below.

| $k$ | $r=0$ | $r=1$ | $r=2$ | $r=3$ |
| --- | ---: | ---: | ---: | ---: |
| even | 1 | 2 | 5 | 8 |
| odd  | 1 | 2 | 9 | 16 |

First count at a centre with both extents at most $2k+1$. The indices
$1,\ldots,k$ split into independent chains $b,2b,4b,\ldots$ starting
at odd $b$. On any chain let $u,v$ count choices from a given index $d$
onwards with $h_d=2$ and $h_d\ge4$, respectively. At the final index,
$2d>k$ and $4d>2k+1$, so $(u,v)=(1,0)$. At a preceding index let
$u',v'$ be the counts at $2d$. Then
$$
u=4u'+4v',\qquad v=u'+5v'.
$$
Indeed $4d\le2k$ and $h_d=2$ allows both signs of the four-point
non-AP option independently. If $h_{2d}=2$, the only option with
$h_d\ge4$ is $h_d=4$ without either six-point insertion.
If $h_{2d}\ge4$, then $8d\le D$ and there are five choices, namely
$h_d=4$ with the two six-point insertions independently optional, or
$h_d=6$. The transition matrix has trace nine and determinant sixteen,
so $u+v$ satisfies the recurrence for $s_j$ with $j$ the number of
doublings remaining. This gives $M_k$.

All possible extents are $2k+i,2k+r-i$ for $0\le i\le r$. When the
longer side reaches $2k+2$, the optional AP at step $k+1$ doubles the
count. The only other change is an additional four-point non-AP option
if $k$ is odd, since precisely then $2k+2=4d$ for an integer $d$.
This $d$ is the final index of its chain, so $h_d=2$ is forced. Only
the sign toward the longer side is available. The next offset $2k+3$
is odd and adds no further option. Summing these factors over the
$r+1$ possible centres gives the table.

## Direct tests

Run `python3 classify.py` from this directory. The generator enumerates the
choices above for orders 5 through 20. It passes every family to the
independent set-intersection test in [checker.py](checker.py) and checks
size, distinctness, the unique common point and the product formula. These tests verify the
constructions. Completeness follows from the preceding proof.

| Orders | Counts of labelled maximum common-point families, in order |
| --- | --- |
| 5–8 | 1, 2, 9, 16 |
| 9–12 | 5, 10, 25, 40 |
| 13–16 | 5, 10, 45, 80 |
| 17–20 | 29, 58, 145, 232 |

As an additional local check, `python3 -OB check_options.py` enumerates
all large sets through each eligible centre for orders 5 through 15.
Against every AP layout in the description, with and without the neutral
step when allowed, it checks that the compatible non-AP sets with just
one new bad pair are exactly the listed options. This tests the local
necessity argument independently of the product formula. The two
arithmetic tables are checked by `check_tables.py`.
