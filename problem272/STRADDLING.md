# Progressions that straddle a point

**Proposition for review.** Let $\mathcal F$ consist of distinct subsets of
$[n]$, $n\ge3$, with empty total intersection. Every two different
members intersect in a nonempty arithmetic progression (AP), with one
and two terms allowed. Suppose some point $c$ has the following property.
Every member missing $c$ is itself an AP and has points on **both** sides
of $c$. Then

$$
|\mathcal F|\le H(n)=1+\binom n2 .
$$

Members containing $c$ can be arbitrary. The APs avoiding $c$ need not
have a common point or a common step. The proof combines two counts with
finite integer inequalities in [straddling.cpp](straddling.cpp).
This is a computer-assisted special case of the stronger nonstarred
question. The requirement on the avoiders is essential to this argument.

Translate $c$ to zero and reflect if necessary so the ground set is
$[-a,b]$ with $a\le b$. Set $m=a+b=n-1$. Write $G$ for the avoiders of
zero and call the other members rooted. We can assume at least two
members. There are no empty sets or singletons. The set $G$ is nonempty,
so $a\ge1$. Choose a shortest $J\in G$, of length $k$. Each step in $G$
is at least 2, since the AP crosses zero without containing it. Thus

$$
2\le k\le\lfloor(n+1)/2\rfloor,\qquad
2\le d\le D=\lfloor m/(k-1)\rfloor .
$$

At each step all AP members of that step lie on one residue line by
pairwise intersection. They are intervals on that line with a common
point, since the greatest left endpoint is at most the least right endpoint.

## First count, using a short avoider

The total number of AP members is at most

$$
A(n)=\max(m,3)+\sum_{2d\le m}
\left(\left\lfloor\frac{(\lfloor m/d\rfloor+2)^2}{4}\right\rfloor-3\right).
$$

The pair members are either a star or contained in a triangle, so there
are at most $m$ for $n\ge4$. For $n=3$ the desired bound follows directly
from the absence of singletons and the empty set, and we only need this
estimate for $n\ge4$. On a line of $w\le\lfloor m/d\rfloor+1$ points,
at most $\lfloor(w+1)^2/4\rfloor$ intervals contain a fixed point.
For length at least three, remove the singleton and the two adjacent
pairs if the point is internal. At an endpoint the number is $w-2$,
at most the stated maximum minus three when $w\ge3$.

All non-AP members are rooted. For distinct nonzero offsets $u,v$ in a
rooted member $R$, let their hull be the progression from
$\min(0,u,v)$ to $\max(0,u,v)$ of step $\gcd(|u|,|v|)$. Every AP
containing $0,u,v$ contains the hull. A pair whose hull is not in $R$
is **defective** and private among rooted members by intersection.
Charge each non-AP having such a pair touching $J$ to one of these pairs.
This uses at most $\binom m2-\binom{m-k}2$ pairs.

For any remaining non-AP $R$, fix $t$ in $R\cap J$, reflecting the
coordinates for this count so $t>0$. Let $s$ be the available length on
this side and $s'$ on the other. Every pair through $t$ has its hull in
$R$. The smallest absolute nonzero offset $h$ in $R$ divides $t$ and
$+h\in R$, by taking the hull with a point of magnitude $h$ (or directly
if $t=h$). In particular all multiples of $h$ from zero to $t$ are present.

* If some $z\in R$ is not divisible by $h$, then $e=\gcd(|z|,t)$
  belongs to $R$ by the hull property, $h\nmid e$, and $e>h$. The pair
  $\{h,e\}$ is defective by minimality of $h$. This allows one row per
  such $h,e$.
* Otherwise some multiple of $h$ is missing between the extremes of
  $R$. Take an extreme $z$ beyond the gap on that side of zero. It is
  negative or exceeds $t$. Again set $e=\gcd(|z|,t)$. We have $h\mid e$
  and $e>h$, since the step-$h$ hull would fill the gap. There is at most
  one row for fixed $t,h,e$ and side of $z$. With two such rows, the
  farther extreme's filled step-$e$ hull contains the nearer extreme.
  Both rows contain $0,h$ and the nearer extreme, so their AP intersection
  fills the nearer row's gap. On the positive side we need $t+e\le s$,
  and on the negative side $e\le s'$.

Thus for each $t\in J$ sum over pairs of positive divisors $h<e$ of
$|t|$, using the side of $t$ as the positive side. The cost is one if
$h\nmid e$, otherwise $[|t|+e\le s]+[e\le s']$. Denote this sum by
$E(t)$. It is at most $\tau(|t|)(\tau(|t|)-1)$, where $\tau$ counts
positive divisors. We have proved

$$
|\mathcal F|\le A(n)+\binom m2-\binom{m-k}2+\sum_{t\in J}E(t). \tag{1}
$$

**Subsequent simplification.** The [pair matching](pair-degree.md#consequences-for-one-point)
applied with $B=J$ proves (1) without the sum of errors. The calculation
here retains the original weaker inequality and is independent of that
matching. We use the two counts separately.

## Second count, using forbidden residues

For each avoider choose a prime power dividing its step but not its
residue. Such a power exists since the residue is nonzero modulo the
step. Keep only the smallest chosen power of each prime. These retained
labels are pairwise coprime. Each step in $G$ is divisible by some
retained label. Each label has its **own original witness** in $G$
missing every multiple of the label.

Use the two smallest labels $p<q$, setting $p=q$ if there is only one.
Let $\mathcal D$ contain the integers from 2 to $D$ divisible by $p$ or
$q$. If $p<q$, also include any such integer divisible by a prime power
larger than $q$ and coprime to $pq$. These are all the steps we must
allow for $G$.

Call a pair of nonzero offsets usable if neither $p$ nor $q$ divides
its gcd. Every rooted member meets both witnesses and hence contains
a nonmultiple of each label. For a rooted non-AP this gives a usable pair,
adding any second nonzero offset if the two choices coincide. Choose such
a pair of minimum gcd $g$. If it is defective we are done. Otherwise the
hull supplies a signed offset of magnitude $g$. Pairing this offset with
any other nonzero offset gives a gcd dividing $g$, still usable. Minimality
implies every offset is a multiple of $g$. Some such multiple is missing
between the extremes since this is a non-AP. Pair the signed $g$ with
an extreme beyond the gap to get a usable defective pair.

Write
$$
w(d)=\lfloor a/d\rfloor+\lfloor b/d\rfloor,\quad
L(d)=\binom{w(d)}2+\lfloor a/(2d)\rfloor,\quad
U=L(p)+[p\ne q](L(q)-L(pq)).
$$

The rooted pairs number at most $k$, since the other point lies in $J$.
For rooted members of size at least three, the [starred count](STAR.md)
gives the bound

$$
\binom m2+\lfloor a/2\rfloor-U.
$$

Indeed every rooted triple uses its own usable pair. Non-APs of size at
least four use the private defective pairs just proved. Rooted APs of
size at least four and step $d$ are charged to covered bad pairs of gcd
$d$, with at most one surplus per step and only when $2d\le a$. Here
bad means that adjoining zero does not give a three-term AP. Those
covered bad pairs cannot be used by a triple or by a private defect.
A rooted AP with step divisible by either label cannot meet its witness.
Hence all charged pairs are usable and the same divisibility filter
applies to the surplus steps. Inclusion-exclusion removes exactly $U$
from the unrestricted pair and step budget.

There is an optional further saving $V$. A good pair makes an AP with
zero, so can only be used by its own triple. Count those usable good
pairs missing $J$. Their triples cannot occur. There are
$g(d)=\lfloor a/d\rfloor+\lfloor a/(2d)\rfloor+\lfloor b/(2d)\rfloor$
good pairs with both offsets divisible by $d$, from the forms
$\{-x,x\},\{-2x,-x\},\{x,2x\}$ for $x>0$. Each point is in at most
three. Thus $V$ may be taken as the exact saving or the lower bound

$$
\max(0,g(1)-g(p)-[p\ne q](g(q)-g(pq))-3k).
$$

It now suffices to show
$$
|G|\le n-k-\lfloor a/2\rfloor+U+V. \tag{2}
$$

For a line with $l$ negative and $r$ positive points and no zero, put
$T(u)=u(u+1)/2$ for $u\ge0$, zero otherwise. The number of intervals
crossing zero with length at least $k$ is

$$
C(l,r)=T(l+r-k+1)-T(l-k+1)-T(r-k+1).
$$

This is increasing in each argument, and for fixed total is greatest at
a balanced split by convexity. Sum these capacities over $\mathcal D$,
using $l+r\le\lfloor m/d\rfloor+1$. For a sharper estimate put
$l_0=\lfloor a/d\rfloor$, $r_0=\lfloor b/d\rfloor$,
$l_1=\lceil a/d\rceil$, $r_1=\lceil b/d\rceil$. Use $C(l_1,r_1)$
if the remainders of $a,b$ sum to at least $d$, and otherwise the
larger of $C(l_1,r_0),C(l_0,r_1)$. Indeed residue $j$ with $0<j<d$
can use an extra left point only if $d-j\le a\bmod d$, and an extra
right point only if $j\le b\bmod d$.

## The tail from 5,000 onward

For $n\ge5000$ we have

$$
A(n)\le\frac5{12}n^2+n(\log n+3),\qquad \tau(u)\le4u^{1/3}.
$$

For the first bound expand $(n/d+2)^2/4$, use the harmonic sum
bound $1+\log n$, and bound $\sum_{d\ge1}d^{-2}$ by $1+2/3$ by
telescoping $1/(d-1/2)-1/(d+1/2)$ from $d=2$. For the second,
$(e+1)/p^{e/3}$ is at most one for primes $p\ge11$. For $2,3,5,7$
its maxima occur at exponents $3,2,1,1$ respectively by consecutive
ratios. Their product is $24/315^{1/3}<4$.

If $k\le n/26$, (1) is at most

$$
\frac5{12}n^2+n(\log n+3)+\frac{n^2}{26}(1+16/17)<H(n)
$$

since $n^{1/3}\ge17$, $(\log n+3)/n$ decreases and $\log5000<9$.
Otherwise $D\le26$. Divide (2) by $n^2$. The term $n-k-\lfloor a/2\rfloor$
is nonnegative. It suffices to compare the sum over $\mathcal D$ of

$$
\min\left\{\frac14(1/d+1/5000)^2,\
             \frac12(1/d+3/5000-1/26)^2\right\}
$$

with the lower bound

$$
\frac12(1/p-3/5000)^2+
[p\ne q]\left(\frac12(1/q-3/5000)^2-\frac1{2p^2q^2}\right).
$$

The first cost counts all crossing endpoint choices. The second counts
all intervals of length at least $k$ in at most $n/d+1$ positions.
For the lower bound use $n/p-2\le w(p)\le n/p$ and similarly for $q$,
subtract the overlap in the pair count, and drop the nonnegative union
of excluded surplus steps. The routine **tail** checks these inequalities
with $D$ enlarged to 26, rounding costs up, individual savings down and
the subtracted overlap up to units of $10^{-9}$. The 97 comparisons
cover every label choice. The smallest certified margin is $0.000773893$.

## Finite inequalities

For $3\le n<5000$ check every $k$ above. The code uses at least three
as the upper bound on the number of pair members even at $n=3$.
The successive tests stop as soon as one proves the desired bound.

1. Use (1) with $k$ times the maximum divisor cost. Then try (2) with
   balanced capacities. In **rough** replace $\lfloor a/2\rfloor$ by
   $\lfloor m/4\rfloor$, use $w(d)\ge\lfloor m/d\rfloor-1$ for each
   label and $w(pq)\le\lfloor m/(pq)\rfloor$ for the overlap, ignoring
   excluded surplus steps and good pairs.
2. Loop over $a=1,\ldots,\lfloor m/2\rfloor$. Use the $k$ largest
   individual costs $E(t)$ in (1). Try (2) with the sharper capacities,
   exact $U$ and lower bound on $V$ in **refined**.
3. For each remaining case enumerate $J$ as $-u+id$ for
   $0\le i<k$, with $2\le d\le D$, $1\le u\le a$,
   $1\le(k-1)d-u\le b$ and $d\nmid u$. Use the actual divisor costs
   and improve the AP count in (1) step by step. At step $d'$ the
   residue is either zero, giving rooted intervals, or a nonzero
   residue of some element of $J$, giving crossing intervals of length
   at least $k$. Take the maximum, since all APs of one step have the
   same residue. On the zero line count the $(1+\lfloor a/d'\rfloor)
   (1+\lfloor b/d'\rfloor)$ intervals through zero, subtracting those
   stopping short of $J$ on both sides. On each other line count
   $C(l,r)$ minus $C(x,y)$ where $x,y$ are the numbers of terms on
   the two sides strictly before the first hit of $J$ moving outwards,
   or the whole side if there is no hit. A singleton at zero cannot
   survive this test. Step lengths of two-term members are unique.
4. If needed, use (2) with the crossing counts from step 3 and exact
   $V$. The step of $J$ must be allowed, and $J$ cannot consist of
   multiples of either label since it meets each witness. When $k=2$,
   either $J$ is the only two-term avoider, or there is a second one.
   It shares one endpoint of $J$ and has a new endpoint on the other
   side of zero. Enumerate that endpoint. At most one rooted pair is
   possible in this case, so replace $k$ by one **only** in the rooted
   pair allowance. Enumerate all crossing intervals by their two
   extents, requiring them to meet both pairs in the second case and
   forbidding other two-term avoiders in the first case.

One small case is handled directly. When $n=7,a=1,k=2$, all avoiders
start at $-1$. There are at most eight, with counts $3,2,1,1,1$ at
steps $2,3,4,5,6$. With at most five, the rooted count is at most
$\binom62+2=17$. With six or seven, at least three are pairs, so at
most one rooted pair occurs. Some avoider has step two and misses all
even offsets, removing the pair resource $\{2,4\}$. This gives at most
$15+1-1=15$ rooted members. With all eight avoiders, a rooted member
missing $-1$ must exist by the empty total intersection. Meeting all
five pairs forces it to be $[0,5]$. Every other rooted member contains
$-1$ and has an AP trace on $[0,5]$ starting at zero. There are at most
$1+\sum_{d=1}^5\lfloor5/d\rfloor=11$ such traces. This proves the
bound $H(7)=22$ in all cases.

### Reproduce

Run from this directory with GCC supporting 128-bit integer intermediates.
No data files or floating-point decisions are used.

~~~sh
g++ -std=c++20 -Wall -Wextra -D_GLIBCXX_ASSERTIONS -O2 straddling.cpp -o straddling
./straddling
~~~

The checked run used GCC 16.2.0. The output was

~~~text
tail label cases 97, minimum slack in billionths 773893
(n,k) by test: short 664586, modular 5579831, local 584
explicit J 279541, failures 0
max D after short test 85, last local n 393, last explicit n 97
~~~

These are checks of numerical inequalities, not an enumeration of all
families or a Lean verification. The program exits unsuccessfully on an
uncovered case or if the finite step limit of 200 is exceeded after the
first test. The tests leave the unrestricted problem open.
