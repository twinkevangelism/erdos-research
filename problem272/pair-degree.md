# Exact pair degree for members that are not progressions

Let $V$ be any set of $n\ge2$ distinct integers and fix $x,y\in V$
with $x<y$. Let $\mathcal A$ consist of distinct subsets of $V$
containing $x,y$, with every intersection of two distinct members
an arithmetic progression (AP).

**Theorem.** At most $n-2$ members are not APs.

The bound is attained, for example on $V=[n]$ with $x=1,y=n$ and
even $n$, by taking every triple through $x,y$. The proof constructs
an injection from the non-AP members to $V\setminus\{x,y\}$
assigning each member a point it contains. No restriction on progression
length is imposed.

## Private points and shared parts

Use affine coordinates sending $x,y$ to $0,1$. For each $A\in\mathcal A$
let $S_A$ consist of $0,1$ together with the other points of $A$
present in another member. A non-AP $A$ having a point outside $S_A$
can be assigned any such private point. It remains to assign points
to the non-AP members with $A=S_A$, and all their points outside
the fixed pair are available.

For these remaining members, any point $z=i/k$ in lowest terms with
$k>0$ forces into $A$ the entire step-$1/k$ progression spanned by
$0,1,z$. Indeed a second member through $z$ meets $A$ in an AP of
step $1/m$ where $k\mid m$. The case $z=0,1$ is immediate. Write

$$
C_k=\{0,1/k,\ldots,1\}, \qquad
J_A=\{k\ge1:C_k\subseteq A\}.
$$

The set $J_A$ is finite, nonempty and closed under taking divisors.
Every reduced denominator in $A$ belongs to $J_A$.

## Two kinds of labels

Each remaining member gets one label, with arbitrary choices in
case of ties. Each label has an associated integer $d\ge2$ such
that $C_d\subseteq A$.

**A missing central progression.** Suppose the least common multiple
of $J_A$ does not belong to $J_A$. Choose the least positive divisor
$b$ of that least common multiple outside $J_A$. Every proper divisor
of $b$ belongs to $J_A$. Also $b$ has at least two distinct prime
factors, since a prime power dividing the least common multiple must
divide one element of $J_A$. Use $b$ as the label. Put $p$ equal
to its least prime factor and $d=b/p$. Then $d\ge2$ and $d\in J_A$.

No two members can have the same label $b$. Their intersection would
contain $C_{b/p}$ and $C_{b/q}$ for distinct prime factors $p,q$
of $b$. Its step would be $1/m$ with $b\mid m$, forcing $C_b$
inside each member.

**A missing extension.** Otherwise let $j=\operatorname{lcm}(J_A)$
belong to $J_A$. Then $A$ is on the step-$1/j$ grid and contains
$C_j$. Since $A$ is not an AP, on at least one side an extreme
point $z$ lies beyond a missing grid point. Write $k_0$ for the
reduced denominator of $z$. Along a chain from $k_0$ to $j$
multiplying by one prime at a time, the grid spanned by $0,1,z$
is present at the start and incomplete at the end. Take the first
failure, at $d=kp$ with $p$ prime and $k$ the preceding denominator.
Use $(d,p,\sigma)$ as the label, where $\sigma$ specifies left or
right. We have $d\in J_A$, and the full step-$1/k$ grid to $z$
is present. In particular the following exterior point belongs to $A$,

$$
u(k,-)=-1/k,\qquad u(k,+)=1+1/k.
$$

No two members can have the same extension label. Their intersection
contains $C_d$ and the nearer of their two chosen extremes, since
both extremes are on the same step-$1/k$ grid and both grids are
filled up to their respective extremes. The intersection therefore
fills the step-$1/d$ grid to the nearer extreme, contradicting
failure at $d$ for the corresponding member.

## Assigning points

For each fixed $d$ there are $\varphi(d)$ available interior points
of reduced denominator $d$ whenever any label occurs at $d$. Every
member labeled at $d$ contains all of them. These point sets are
disjoint for different $d$.

Let $q$ be the least prime factor of $d$ and let $\omega(d)$ count
distinct prime factors. The possible central labels $b=dp$ have
$p\le q$, with $p=q$ excluded if $d$ is a prime power. There are
at most $2\omega(d)$ extension labels. The resulting total is
at most $\varphi(d)$ except in these cases.

| $d$ | Central labels at most | Extension labels at most | $\varphi(d)$ | Maximum excess |
|---:|---:|---:|---:|---:|
| 2 | 0 | 2 | 1 | 1 |
| 3 | 1 | 2 | 2 | 1 |
| 6 | 1 | 4 | 2 | 3 |
| 10 | 1 | 4 | 4 | 1 |
| 12 | 1 | 4 | 4 | 1 |

Here is the arithmetic verification. If $d=q^a$ and $a\ge2$ then
the total is at most $(q-2)+2=q\le\varphi(d)$. For prime $q\ge5$
the number of primes below $q$ is at most $q-3$ because $4$ is
composite, giving the result. For two distinct prime factors $q<r$
the total is at most $q+3$. If $q\ge3$, then
$(q-1)(r-1)\ge(q-1)(q+1)\ge q+3$. If $q=2$ and $r\ge7$ then
$r-1\ge6$. For $r=3,5$ the only failures of $\varphi(d)\ge5$
are $6,12,10$. With at least three prime factors and $q=2$ one
has $\varphi(d)\ge8\cdot2^{\omega(d)-3}\ge1+2\omega(d)$.
For $q\ge3$ each additional prime at least doubles the two-prime
lower bound, while the label bound increases by just two.

For each exceptional value with actual excess, first assign as
many exterior points as the excess, as follows.

* At $d=2$ use $u(1,-)$ for the corresponding left extension.
  At $d=3$ use $u(1,+)$ for the corresponding right extension.
  Positive excess requires both extension labels in either case.
* At $d=6$ use any required number of the occurring extension
  labels and assign their own points $u(k,\sigma)$, with $k=2,3$.
  The number of extension labels suffices since there is at most
  one central label.
* At $d=10$ use $u(5,-)$ and at $d=12$ use $u(4,-)$ for the
  respective extension labels. Positive excess requires every
  possible extension label at the corresponding $d$.

These exterior points are all distinct. Assign the remaining labels
injectively to the interior points of their respective denominators.
Together with the private assignments this proves the theorem.

## Consequences for one point

Let $\mathcal F$ be an arbitrary admissible family on $V$. Fix $c\in V$
and $B\subseteq V\setminus\{c\}$, with $|B|=t$. The number of
non-AP members containing $c$ and meeting $B$ is at most

$$
\binom{n-1}{2}-\binom{n-1-t}{2}.
$$

For each $y\in B$, apply the matching independently to the pair
$c,y$. A member $A$ being counted receives a matched point
$z\in A\setminus\{c,y\}$ for each $y\in A\cap B$. Charge weight
$1/|A\cap B|$ to $\{y,z\}$ for each such $y$. This charges one
unit per member. For each fixed first point $y$ no second point
is used twice. Thus a pair with just one endpoint in $B$ receives
at most one unit. A pair with both endpoints in $B$ receives at
most half a unit in each direction. Counting the available pairs
proves the bound. In particular it applies to all non-AP members
through $c$ if $B$ is any member avoiding $c$.

There is a useful version by size. For $s\ge3$, the number of
non-AP members of size at least $s$ through $c$ is at most
$(n-1)(n-2)/(s-1)$ by summing the pair bound over $y\ne c$.
More generally, if $A_0$ is any member of size $r$ and for each
$x\in A_0$ some member $B_x$ avoids $x$, the entire non-AP count
is at most

$$
\sum_{x\in A_0}
\left(\binom{n-1}{2}-\binom{n-1-|B_x|}{2}\right).
$$

Indeed every non-AP member meets $A_0$ and must meet $B_x$ for
any selected $x$ in its intersection with $A_0$.

## Ordered transversals and a finite criterion

The one-point corollary also has an integral proof. Order $B$ as
$b_1,\ldots,b_t$ and group the rows by the first $b_i$ present.
In group $i$ apply the theorem with pair $c,b_i$ after deleting the
earlier $b_j$ from the ground set. This assigns distinct points $z$
to at most $n-i-1$ rows. The resulting unordered pairs $\{b_i,z\}$
are distinct across groups too, since $b_i$ is the first point of
$B$ in the pair. Summing recovers the corollary. Such an assignment
need not be a defective pair in the sense of the [starred count](STAR.md).
It does not automatically avoid the pairs charged to AP members there.

Now take a nonstarred family on $[n]$, $n\ge4$, of at least two members.
Suppose $x_1,\ldots,x_r$ are distinct points meeting every non-AP member.
For each $i$ choose a member $B_i$ avoiding $x_i$, and set
$t_i=|B_i\setminus\{x_1,\ldots,x_{i-1}\}|$. Group the non-AP members
by their first $x_i$. These rows live on $n-i+1$ points and must meet
the remaining part of $B_i$. The one-point corollary bounds the total
number of non-AP members by

$$
\sum_{i=1}^r\left(\binom{n-i}2-\binom{n-i-t_i}2\right).
$$

For AP members use the [separate interval count](STRADDLING.md#first-count-using-a-short-avoider)
$A(n)$, which does not need the straddling hypothesis. Therefore
a sufficient condition for the stronger bound $1+\binom n2$ is

$$
A(n)+\sum_{i=1}^r
\left(\binom{n-i}2-\binom{\max(0,n-i-s)}2\right)
\le 1+\binom n2
$$

whenever all $|B_i|\le s$. For instance at $n=256$ a transversal
of two points for the non-AP members suffices if each of those points
is avoided by some member of size at most nine. These two witnesses
may differ. No size cap is put on the other members or their intersections.

| $n$ | $A(n)$ | Largest $s$ for $r=1$ | $r=2$ | $r=3$ | $r=4$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 64 | 1800 | 3 | 1 | 1 | 0 |
| 128 | 7032 | 8 | 4 | 2 | 2 |
| 256 | 27703 | 20 | 9 | 6 | 4 |
| 512 | 109547 | 43 | 21 | 14 | 10 |
| 1024 | 435203 | 90 | 44 | 29 | 21 |

The table maximizes $s$ in the displayed sufficient condition only.
Values below two give no applicable witnesses. For a uniform consequence,
when $n\ge512$ and $rs\le n/16$ the sum is at most $n^2/16$.
Using $A(n)\le5n^2/12+n(\log n+3)$ proves the desired bound since
$(\log n+7/2)/n<1/48$ at 512 and decreases. In particular, take any size-$r$ member of a hypothetical counterexample
of order at least 512. Its $r$ points are a transversal. At least one of
these points must have **all** its avoiders larger than $n/(16r)$.
The point may depend on the member.

## Finite sanity check

Run the following from this directory.

~~~sh
python3 -OB check_pair_degree.py
~~~

The script recomputes the table and tests the matching by Hall's
condition on the full integer intervals of orders 3 through 9. For
each fixed pair it enumerates every nonempty pairwise compatible
subfamily of non-AP rows containing the pair, checking that the union
outside the pair is at least as large as the subfamily. AP rows can be
ignored for this test as taking a subfamily preserves compatibility.
Every subfamily of a tested family also occurs in the enumeration.

The counts by order were 0, 7, 61, 478, 3,574, 29,927 and 279,306,
with the choice of fixed pair included. All 313,353 checks passed.
This finite test is independent of the label construction. The
all-order assertion relies on the written proof.
