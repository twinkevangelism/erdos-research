# Large nonprogression members are sparse

Let $\mathcal F$ consist of distinct subsets of $[n]$ such that any
two distinct members meet in a nonempty arithmetic progression (AP).
No length cap is assumed. Write $D(n)=\max_{1\le a\le n}\tau(a)$,
where $\tau$ counts the positive divisors.

**Theorem.** For an integer $R\ge20$, the number of members of size
at least $R$ that are not APs is at most

$$
100 n^2/R + 2nD(n)^2.
$$

In particular this number is $o(n^2)$ whenever $R\to\infty$.
For completeness $\tau(a)\le C a^{1/4}$ for an absolute constant
$C$. For each prime $p\ge16$ and exponent $e\ge0$ use
$e+1\le 2^e\le p^{e/4}$. For each smaller prime multiply by the
finite factor $\sup_{e\ge0}(e+1)p^{-e/4}$ and multiply over primes.

## Members without a long progression

First take the subfamily of members of size at least $R$ containing
no AP of length at least $9/10$ their own size. If nonempty choose
its smallest member $A$, of size $r\ge R$.
For each fixed pair of points use the shared parts and labels of
[the pair-degree argument](pair-degree.md) within this subfamily.
The label proof applies directly to any non-AP shared part, even
when the original member has further private points. Indeed a shared
point forces its grid into the shared part, and any grid forced by
an intersection of two members belongs to both their shared parts.
The reduced denominators divide the distance of the fixed pair.
A central label $b$ determines the unordered pair $b/p,b/q$ for
its two least distinct prime factors $p,q$. They are incomparable
under divisibility, and their lcm recovers $b$. An extension label
determines the comparable pair $d,d/p$ and a sign. Hence each
unordered pair of distinct divisors supplies at most two labels.
This proves there are at most $D(n)^2$ members through the pair
whose shared part is not an AP. Each other member through the
pair has at least $r/10$ private points. Hence at most
$10n/r+D(n)^2$ members contain any given pair.

Through any fixed point there are at most
$(n-1)(10n/r+D(n)^2)/(r-1)$ members, by summing over the other
point of a pair. Since every member meets $A$, this subfamily has
size at most

$$
\frac{r(n-1)}{r-1}(10n/r+D(n)^2)
\le 20n^2/R+2nD(n)^2.
$$

## Members containing a long progression

For each remaining non-AP $A$ of size at least $R$, choose a longest
progression $I_A$ in $A$. Put $E_A=A\setminus I_A$. Thus

$$
1\le |E_A|\le |I_A|/9.
$$

Group these members by $h\le |I_A|<2h$, where $h$ runs over
$0.9R\cdot 2^i$ for integers $i\ge0$, and then by the step $d$ of
$I_A$. Fix such a group. We show it has at most $16n$ members,
across all residue classes together.

**Overlap estimate.** Suppose $z\in E_A\cap E_B$ for distinct
members of the group. Then

$$
|I_A\cap I_B|<h/3 .
$$

For an overlap of $q\ge2$ points, the intersection $A\cap B$
contains two consecutive points of the step-$d$ overlap. Hence
its step divides $d$. It cannot equal $d$, because it contains
$z$ outside $I_A$. The step-$d$ AP from the overlap to $z$ would
extend $I_A$ inside $A$, contradicting maximality. For a proper
divisor, between consecutive points of the overlap there must be
at least one extra point in $E_A$. Thus
$q\le1+|E_A|<1+2h/9\le h/3$ as $h\ge18$.

For fixed $z$ as an exterior point, in any one residue class the
left endpoints of the $I_A$ in units of $d$ are therefore separated
by more than $2h/3$. Three consequences will be used.

1. At most $6$ such progressions meet a specified step-$d$
   interval of length below $2h$. All meeting progressions are
   in its residue class and their left endpoints span less than
   $4h$ grid units.
2. At most $3$ such progressions contain a specified point, by
   the same argument with left endpoint span below $2h$.
3. There are at most $2n/h$ such progressions altogether. The
   initial $\lceil h/2\rceil$ points of each are disjoint across
   all residue classes by the separation.

Choose $A_0$ in this group with $e_0=|E_{A_0}|$ as small as possible.
Every member meets $A_0$. Count the possible ways this occurs.

* If $I_A$ meets $I_{A_0}$, choose any $z\in E_A$.
  Consequence 1 bounds the count by $6n$.
* If $E_A$ meets $A_0$, take $z$ in the intersection. Since
  $|A_0|<20h/9$, consequence 3 bounds the count by $40n/9$.
* If $I_A$ meets $E_{A_0}$, count all choices of $x$ in this
  intersection and $z\in E_A$. Consequence 2 gives at most
  $3 e_0 n$ choices including the member. Each member counted in
  this case contributes at least $e_0$ choices, so there are at
  most $3n$ such members.

The sum is below $16n$. The number of steps for a given $h$ is
at most $(n-1)/(h-1)\le2n/h$. Summing over the geometric sequence
of $h$ gives at most

$$
32 n^2\sum_{i\ge0}(0.9 R\cdot 2^i)^{-1}
=64n^2/(0.9R)<80n^2/R
$$

members. Adding the first subfamily proves the theorem.

## Small members and an avoider

If the subfamily of non-AP members of size less than $R$ is nonempty
and has no common point, choose one such $A$ and for each $x\in A$
another such $B_x$ avoiding $x$. Every member meets $A$ at some
$x$ and $B_x$ at some other point. By the unrestricted non-AP
pair-degree bound, there are at most $R^2(n-2)$ non-AP members
in the entire family.

If instead the small non-AP members all contain $c$, let $B$ be
an avoider of $c$ of size $t$. Then the number of **all** non-AP
members through $c$ is bounded by

$$
\binom{n-1}{2}-\binom{n-1-t}{2}.
$$

This is the weighted corollary of [the pair-degree theorem](pair-degree.md),
since every rooted member must meet $B$.
