# Arbitrary non-AP triples

**Theorem for review.** Let $n\ge14$. Let $F$ consist of distinct subsets
of $[n]$ with empty total intersection, every two distinct members having
nonempty arithmetic-progression (AP) intersection. One and two terms are
allowed. If **every non-AP member has size three**, then
$$
 |F|\le H(n)=1+\binom n2.
$$
The triples need not share a point. This is a computer-assisted special
case of the nonstarred question.

More generally, it suffices to be able to choose a triple inside each
non-AP member so that

* the smallest AP containing the triple is not contained in its member,
* the chosen triples meet one another, and
* each chosen triple meets every AP member.

Indeed any AP containing three specified points contains their hull, the
progression between their extremes with step the gcd of their two gaps.
Consequently no other member contains a chosen triple. Replace each
non-AP member by its chosen triple. They remain distinct non-APs and
all intersections involving them have one or two points. Replacing by
subsets preserves empty total intersection. This gives the first setting.

## The triples with no common point

Write $T$ for the family of non-AP triples. If $T$ is empty or has a
common point $c$, the [rooted theorem](TRANSVERSALS.md) applies, choosing
$c$ arbitrarily in the empty case. Otherwise, there are no empty or
singleton members in $F$. There are at most three pair members. Indeed
pairwise intersecting pairs either lie in a triangle or share a centre.
In the latter case a triple in $T$ missing that centre must contain all
the other endpoints.

We use the three-set case of the Hilton–Milner bound, $|T|\le 3n-8$.
Here is a short proof for this range of $n$.

* If no two points meet all of $T$, fix $A\in T$, for each $x\in A$
  fix $B_x\in T$ missing $x$, and for each $y\in B_x$ fix
  $C_{xy}\in T$ missing $x,y$. Every triple of $T$ has the form
  $\{x,y,z\}$ for such choices with $z\in C_{xy}$, by intersection.
  There are at most $27\le 3n-8$ possibilities.
* Otherwise let $\{x,y\}$ meet all of $T$ and put $r=n-2$. There are
  at most $r$ triples using both. The triples using just one of $x,y$
  give two nonempty families of pairs on the remaining $r$ points.
  Every pair in either meets every pair in the other. Their combined
  size is at most $2r-2$. Indeed if one family is a singleton, the other
  has size at most $2r-3$. If both have at least two pairs, both have
  size at most $r$, since the pairs meeting two specified distinct
  pairs number $4$ for disjoint pairs and $r$ for intersecting ones.
  If either family contains disjoint pairs the sum is therefore at
  most $r+4\le 2r-2$. Otherwise each family has at most $r-1$ pairs
  by the triangle or common-centre description above. This proves
  $|T|\le r+(2r-2)=3n-8$.

## Bounding AP members

Write $M=3n-8$. The [global AP count](STRADDLING.md#first-count-using-a-short-avoider),
now with three pairs, gives at most
$$
 W(n)=3+\sum_{2d<n}
 \left(\left\lfloor(\lfloor(n-1)/d\rfloor+2)^2/4\right\rfloor-3\right)
$$
AP members. All APs of one step share a residue and have a common term
by pairwise intersection of intervals in that residue. The summands
bound the numbers of such intervals of length at least three.

For $n\ge500$, the estimate $W(n)\le5n^2/12+n(\log n+3)$ from the
same argument gives $W(n)+M\le H(n)$, since $n/12-\log n-13/2$ is
positive and increasing there. For $14\le n<500$ the integer check
in [triples.cpp](triples.cpp) gives $W(n)+4\le H(n)$ throughout and
$W(n)+M\le H(n)$ apart from some orders at most 46.

If every two triples in $T$ meet in two points, then $|T|\le4$.
In fact take $\{a,b,c\}$ and $\{a,b,d\}$ in $T$. A triple missing
$a$ must be $\{b,c,d\}$, and one missing $b$ must be $\{a,c,d\}$.
Both exist. Any triple meeting all four in at least two points is
contained in $\{a,b,c,d\}$. This case is therefore finished.

## The remaining finite inequality

For a list $Q$ of non-AP triples, define $U(Q)$ as follows. Begin with
three for the pair members. At each step $d$, list every AP of that
step and length at least three meeting every triple in $Q$ in one or two
terms. For each point count the listed APs of this step containing it.
Add the largest such count at this step. If all entries of $Q$ are in
$T$, then $U(Q)$ bounds the number of AP members, since containing an
entire non-AP triple is forbidden and members of one step share a term.

Suppose $|F|>H(n)$. The program uses the following successive upper bounds.

1. Enumerate all non-AP triples on zero-based indices, retaining $A$
   only when $U(A)+M>H(n)$. Join two retained triples $A,B$ when they
   meet and $U(A,B)+M>H(n)$. Include loops, so each retained triple
   is its own neighbour. All triples of $T$ survive and are mutual
   neighbours.
2. Enumerate joined $A,B$ meeting in exactly one point $x$. Some such
   pair belongs to $T$ by the four-triple case. Its common neighbours
   contain all of $T$. Skip if their number plus $U(A,B)$ is already
   at most $H(n)$. Otherwise enumerate each common neighbour $C$ missing
   $x$. At least one such $C$ belongs to $T$ since $T$ has no common point.
3. For this choice let $V$ be the common neighbours of $A,B,C$ and put
   $s=\min(M,|V|)$. If $A,B,C\in T$ we have $T\subseteq V$. Skip if $s$
   plus any one of the three pair bounds or $U(A,B,C)$ suffices.
4. Sort $U(A,B,C,D)$ over all $D\in V$. If $|T|=j$, at least $j$ of
   these values bound the number of AP members from above, one for each
   $D\in T$. The $j$-th largest value is thus also an upper bound.
   The verifier checks that adding $j$ to that value gives at most
   $H(n)$ for every $1\le j\le s$.

These alternatives exclude a counterexample under the stated
hypotheses. The argument does not supply the required intersecting
choice of triples for arbitrary larger non-AP members.

## Reproduction

In addition to the checks in [TRANSVERSALS.md](TRANSVERSALS.md), run

~~~sh
g++ -std=c++20 -O3 -Wall -Wextra -pedantic -D_GLIBCXX_ASSERTIONS triples.cpp -o triples
./triples
~~~

The output is

~~~text
Single triples 156900
Intersecting pairs including diagonal 488263
Witness triples 52152
Sorted refinements 152
~~~

The check uses integer arithmetic and needs no input files.

The planned finite check enumerates surviving triples first, then pairs,
then triples of witnesses and finally the sorted bounds as above. It is
deterministic and single-threaded. A repeat with GCC 16.2.0 completed all
orders 14 through 499 in about 3.6 seconds excluding compilation.
