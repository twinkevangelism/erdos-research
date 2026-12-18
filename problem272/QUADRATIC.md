# Quadratically many exceptions at a point

**Theorem for review.** Let $n\ge300$. Let $F$ consist of distinct subsets
of $[n]$ with empty total intersection, such that every two different
members intersect in a nonempty arithmetic progression (AP). Singletons
and pairs count as APs. If some point $c$ is missed by at most
$\lfloor n^2/250\rfloor$ of the **non-AP** members, then
$$
 |F|\le H=1+\binom n2.
$$
There is no cap on the number of APs missing $c$. At $n=300$, for
example, the hypothesis allows 360 non-AP exceptions. The previous
[exception estimate](EXCEPTIONS.md) allowed 74 for the weaker conclusion
$H+\lfloor(n-1)/4\rfloor$. See [the application](EVENTUAL.md) for a
consequence without any exception hypothesis at much larger orders.

This is a written argument with finite arithmetic checks. It builds on
the local counting arguments in this directory. The key change in the
aligned case is to keep a positive weight on the AP count even at steps
where no AP misses the chosen point.

## Two counts

Suppose $|F|>H$. Translate $c$ to zero in $[-A,B]$, write $m=A+B=n-1$,
and call members containing zero rooted and the others avoiders.
Let $T$ count non-AP avoiders and let $k$ be the shortest length among
**all** avoiders. There is at least one, and no empty or singleton
member. Let $Z$ count AP members and $v$ count rooted pairs. Each
other endpoint of a rooted pair belongs to every avoider, so $v\le k$.
Two such endpoints cannot differ by 1, 2 or 3 by [the interval
bound](INTERVAL.md) and [the prime-gap bound](PRIME_GAP.md). Thus
$v\le\lceil n/4\rceil$. Also $k<2n/3$ by the [near-star bound](NEAR.md).

Use the [pair matching](pair-degree.md) on the rooted non-APs, each
of which meets a fixed shortest avoider. Their number is at most
$\binom m2-\binom{m-k}2$. Since $H=n+\binom m2$,
$$
 Z+T>n+\binom{m-k}2\ge (n-k)^2/2-n/2. \tag{1}
$$
From [the common-term AP count](MIXED.md), with
$J_d=\lfloor(\lfloor m/d\rfloor+2)^2/4\rfloor-3$,
$$
 Z\le m+\sum_{2d\le m}J_d
 \le 0.41125 n^2+m(1+\log(n/2))+1 .
$$
Indeed $J_d\le n^2/(4d^2)+m/d-2$, the sum of inverse squares is
less than $1.645$, and $m-2\lfloor m/2\rfloor\le1$. The last two
terms together, divided by $n^2$, are at most $(1+\log(n/2))/n$.
This decreases and is at most $6.5/300$ for $n\ge300$ (use
$\log 150<5.5$). It is also at most $12/5000$ for $n\ge5000$. With $T\le n^2/250$, (1) gives
$$
 k>n/16,\qquad k>0.085n\quad\text{if } n\ge5000. \tag{2}
$$
In particular all pair members are rooted.

An AP avoider is aligned if its step divides its first translated
coordinate. Such an avoider lies on one side of zero. Reflect to put
all aligned avoiders on the positive side, possible since they meet
one another. We apply local counts to the family obtained by deleting
the $T$ non-AP avoiders. These counts require compatibility of retained
members, and do not require that their total intersection stay empty.

## Every AP avoider aligned, including none

Assign each rooted non-AP to the largest gcd of a defective pair as in
[MAXIMAL_GCD.md](MAXIMAL_GCD.md). At step $d$, let $K_d$ count pairs
of distinct nonzero offsets with gcd $d$, $U_d$ count AP members of
step $d$ and size at least three, and set
$$
 E_d=\#\{\text{assigned members at }d\}+U_d-K_d,\qquad X=\sum_d E_d .
$$
Then $X=|F|-T-v-\binom m2>n-T-v$ and by the pair matching,
$X\le\sum_d U_d-\binom{m-k}2$. Consequently
$$
 10(n-v-T)+\binom{m-k}2<\sum_d(9E_d+U_d). \tag{3}
$$

### Inactive steps

If there is no AP avoider of step $d$, the APs here are rooted. When
there is none, $E_d\le0$ by privacy. Otherwise let $L,R$ be the greatest
attained left and right extents in units of $d$, $s=L+R\ge2$.
Complete to the rectangle of all rooted APs of size at least three.
It has
$$
 J=(L+1)(R+1)-1-[L>0]-[R>0]
$$
cells. Let $K(L,R)$ count all primitive (coprime) pairs of distinct
nonzero points in $[-L,R]$. Each assigned member uses a different
primitive defect, which cannot occur in any actual cell. The two
one-sided sets of pairs are already covered by attainment of $L,R$.
Each newly covered mixed primitive pair $(-i,j)$ requires a different
missing cell $(i,j)$. Thus $E_d\le J-K(L,R)$, including when either
extent is zero. This uses [the starred rectangle argument](STAR.md)
with the triples included. In particular
$$
 9E_d+U_d\le 10J-9K(L,R). \tag{4}
$$
At span $s$, take the maximum bound up to and including $s$, starting
from zero. The only increases in that envelope, using the sieve below
above span 500, are

| $s$ | 2 | 3 | 4 | 7 | 8 | 10 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| increase | 1 | 2 | 12 | 2 | 14 | 1 | 23 |

Since $ds\le m$, each increase contributes at most $m/s$ times its
amount. Inactive steps together therefore cost at most $863m/105$.

### Active steps

At a step with an aligned avoider use the notation and local estimate
(1) of [MAXIMAL_GCD.md](MAXIMAL_GCD.md). In scaled coordinates the
ground is $[-a,b]$, the avoider intervals have common core $[L,R]$,
and $t$ is the greatest right endpoint of a rooted AP at this step,
or $L-1$ when absent. The combined rectangle count $C$ bounds $U_d$.

* For $t<R$, put $s=a+t+b-R$. The three-block argument there, including
  the overlap allowance $(t-L+1)(b-R)$, bounds $E_d$ by
  $P+2\sqrt{s+1}-K_0$, where $P=\lfloor s^2/4\rfloor+s+1$
  and $K_0$ counts primitive pairs in the three blocks
  $[-a,-1],[1,t],[R+1,b]$.
* For $t\ge R$, put $s=a+b$. The corresponding bound is
  $P+2\sqrt{s+1}-K_0$ with $P=\lfloor s^2/4\rfloor+2s+1$
  and $K_0=K(a,b)$.

In both branches $C\le P$, since the terms added to $C$ before
bounding by $P$ are nonnegative. It follows that
$$
 9E_d+U_d\le10P+\lfloor18\sqrt{s+1}\rfloor-9K_0\le909 . \tag{5}
$$
This uses only the local counting argument, valid also when the only
active step is 1.

### Checking (4) and (5)

All binomials with top argument below 2 count as zero. For centred
blocks use $u_p=\lfloor s/p\rfloor$ and $\delta=1$. For three blocks
use $u_p=\lceil s/p\rceil$ and $\delta=2$. In either case use
$$
 K_0\ge\binom s2-\sum_{p\le s}\binom{u_p}2+
 \sum_{3\le p\le23}\binom{\lfloor s/(2p)\rfloor-\delta}2
$$
with prime indices. A prime common to a pair is at most $s$, by
magnitude for the first two blocks or difference within the third.
The number of multiples of $2p$ has the displayed lower bound on
summing floors over the blocks. Adding back these pairs is valid
because each is already subtracted for 2 and for each such odd prime.

For $s\ge5000$ the lower bound is at least
$$
 0.294s^2-((1+\log s)/2+7/4)s .
$$
Indeed use $\sum p^{-2}<0.46$ from [STAR.md](STAR.md),
$\sum_{p\le s}1/p\le\log s$, the upper bound $(x^2+x)/2$ on
$\binom{\lceil x\rceil}2$ and the lower bound $(x^2-7x)/2$ on
$\binom{\lfloor x\rfloor-2}2$. The odd primes through 23 give
$\sum 1/(8p^2)>0.024$ and $\sum 7/(4p)<7/4$.
This makes both weighted bounds nonpositive, by dividing by $s^2$
and checking 5000. For smaller spans the routine **weights** tests
(5) at all $s=0,\ldots,4999$. In (4) it counts primitive pairs directly
for every split through span 500 and uses the centred sieve with
$J\le\lfloor s^2/4\rfloor+s-2$ thereafter.

### Summation

If $b_*$ is the number of active steps then $b_*k\le m$ because
each active step $d$ satisfies $dk\le m$. By (2), $b_*\le15$.
For $b_*\le1$, $b_*=2$ and $b_*\ge3$ respectively, use
$(w,j)=(1/3,1),(1/2,2),(2/3,15)$. Then $m-k\ge wn-1$ and
$b_*\le j$. For each of these three choices,
$$
 10(n-(n+3)/4-n^2/250)+(wn-1)(wn-2)/2
 >909j+(411/50)n .
$$
The difference has positive leading coefficient and positive value and
derivative at 300. Since $863/105<411/50$, this contradicts (3).

## At least one unaligned AP avoider

For each unaligned step choose a prime power dividing the step but
not the residue. Let $p$ be the smallest chosen power and put
$D=\lfloor m/(k-1)\rfloor$. We have $p\le D$. Its witness avoids
every multiple of $p$. Repeat the charging argument of
[MIXED.md](MIXED.md) using the largest defective gcd **not divisible**
by $p$. Its proof of the existence of this defect uses only that
witness and the rooted member being charged. The reserved budget of
pairs is $\binom{\lfloor A/p\rfloor+\lfloor B/p\rfloor}2$.

Let $G$ count the unaligned AP avoiders and let $E$ be the sum of the
excesses on the remaining budgets, as in (2) there. We must have
$$
 v+T+G+E> n+\binom{\lfloor A/p\rfloor+\lfloor B/p\rfloor}2 . \tag{6}
$$
With any aligned AP avoider present, inactive steps contribute at
most zero to $E$ by the unused negative triple in [MIXED.md](MIXED.md).
An active aligned step $d$ has $p\nmid d$, $dk\le m$, and its excess
is bounded both by the number of its avoiders and by 131 if
$p/\gcd(p,d)=2$, or 19 otherwise, by the local bounds there.
With no aligned AP avoider the same rectangle count for rooted APs
leaves at most one unit per step with both extents at least two,
hence $E\le\lfloor m/4\rfloor$ by [STAR.md](STAR.md). Indeed the
assigned defects at each allowed step are still private among rooted
rows and cannot be covered by their APs.

### Finite range

For $300\le n<5000$ the routine **unaligned** compares (1) and (6).
Here are the details to reproduce its coverage. At step $d$, write
$w=\lfloor m/d\rfloor+1$ and $P(x)=\binom{x+1}2$ for positive $x$,
zero otherwise. The number of APs at that step with length at least $l$
is at most
$$
 U(d,l)=P(w-l+1)-P(\lfloor(w-1)/2\rfloor-l+1)
               -P(\lfloor w/2\rfloor-l+1).
$$
They lie in one residue class and have a common term by interval
intersection. Subtract the intervals strictly on either side of that
term and use convexity as in [MIXED.md](MIXED.md).

Start with the least $l\ge2$ that (1) allows for $k$, using the global
integer AP bound and $T\le\lfloor n^2/250\rfloor$. The test requires
$l\ge3$. Try every prime power $p\le\lfloor m/(l-1)\rfloor$.
The witness gives $k\le k_*=\lfloor m/p\rfloor+1$. At multiples of
$p$ the only possible APs are unaligned avoiders. Thus a new AP bound
is
$$
 Z\le k_*+\sum_{2d\le m,\ p\nmid d}J_d+
 \sum_{d\le m/(l-1),\ p\mid d}U(d,l).
$$
Here $k_*$ bounds all pair members. Increase $l$ whenever (1) with
this bound forces an increase, discarding $p$ if $l>k_*$. Each update
preserves $l\le k$ for any actual example. The routine **min_k**
inverts the integer triangular number in (1), including strictness.

For $1\le d\le m/(l-1)$ allow $u_d=U(d,l)$ if a prime power at least
$p$ divides $d$, zero otherwise. For $p\nmid d$ and $dl\le m$ let
$e_d$ be the lesser of the applicable excess cap (131 or 19) and
$P(\lfloor m/d\rfloor-l+1)$, the count of intervals of length at
least $l$ on the positive line. Otherwise put $e_d=0$.
Aligned and unaligned avoiders cannot have the same step. Hence
$$
 G+E\le\max\left(\sum_d\max(u_d,e_d),\
                    \lfloor m/4\rfloor+\sum_d u_d\right).
$$
With $v\le k_*$ and $\lfloor A/p\rfloor+\lfloor B/p\rfloor
\ge\lfloor m/p\rfloor-1$, this contradicts (6) in every case checked
in the claimed range.

### Infinite range

For $n\ge M=5000$, put $\alpha=0.085$. By (2), $D\le11$. At most
ten active aligned steps are possible since step $p$ is excluded.
For $d\le11$, applying the interval bound with $l=\lceil\alpha n\rceil$
gives
$$
 U(d,l)/n^2\le W_d=
 (1/d-\alpha+3/M)^2/2-\max(0,1/(2d)-\alpha-1/M)^2 .
$$
For the first term use $w\le n/d+1$. In each subtracted term use
$\lfloor(w-1)/2\rfloor=\lfloor(n-1)/(2d)\rfloor\ge n/(2d)-1$.
For every $p\in\{2,3,4,5,7,8,9,11\}$ one has
$$
 \sum_{d=p}^{11}W_d+\max(1310/M^2,1/(4M))+1/250
 \le (1/p-3/M)^2/2 .
$$
The minimum margin is $471/110000000$ at 11. The right hand side is
at most the reserved binomial divided by $n^2$, since the sum of
floors is at least $n/p-2$. Together with $v\le n$ this contradicts
(6), completing the proof.

## Reproduction and limits

Run from this directory. The first two commands replay imported
numerical bounds. The last Python script is optional.

~~~sh
g++ -std=c++20 -O2 -Wall -Wextra mixed.cpp -o mixed && ./mixed
python3 -OB check_prime_gap.py
python3 -OB check_quadratic.py
python3 -OB check_quadratic_z3.py
~~~

The [standard-library check](check_quadratic.py) uses integers and
fractions. The deterministic one-thread run with Python 3.12.16 took
about four seconds. The exploratory interval 200 through 4999 left 46
orders inconclusive in the unaligned test, the last at 253. None was
at or above 300. The aligned proof here starts at 300. The mixed and
prime-gap replays reproduced the local caps and 338345 cuts respectively
(GCC 16.2.0 and the same Python, about nine seconds including compilation).

The optional [Z3 check](check_quadratic_z3.py) uses the Python package
**z3-solver** (tested with 5.5.0.0). It found no violating real parameters
in 14 polynomial tests, including the three aligned cases and the eight
prime powers with $1/n$ variable. As a control it found a violation of
the relaxed comparison at $p=11$, $n=5000$ with $1/240$ in place of
$1/250$. This only detects a limitation of that estimate. It does not
exhibit an actual set family. The check took about three seconds.

No solver verifies the combinatorial reductions here. No Lean proof
of this result or claim of priority is made.
