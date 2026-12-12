# Three points meeting every member at least twice

**Claim for review.** On $[n]$, suppose every two distinct members
of $\mathcal F$ intersect in a nonempty arithmetic progression (AP).
Suppose there are three distinct points $a<b<c$ such that every member
contains at least two of them. Then

$$
|\mathcal F|\le H(n)=1+\binom n2.
$$

This does not require the three pairs to be members. Equivalently each
of $\{a,b\},\{a,c\},\{b,c\}$ is a transversal, meaning it meets every
member. No assumption on the total intersection is needed.

**Consequence.** In any nonstarred counterexample to $H(n)$, all actual
two-element members must form a star if present. Indeed a pairwise
intersecting family of edges is a star or a triangle. A triangle of
members supplies the three transversals above. If there are at least
two edges through a common centre $x$, let $L$ be their other endpoints.
The gcd of differences of elements of $L$ must exceed one. Otherwise every
two distinct members avoiding $x$ would intersect in an interval, since
they share $L$ and the step must divide that gcd. They have a common
point in $L$, so the [interval theorem](../INTERVAL.md) applies.
The same reasoning applies to a star of transversal pairs whether or
not they are members. In particular its leaves must all be congruent
modulo some prime when there are at least two of them.

## Counting AP and non-AP members together

Let $P$ count **all possible** AP subsets of $[n]$ that meet the three
points at least twice. For $x<y$ the number of APs containing both is

$$
F(x,y;y-x),\qquad
F(x,y;g)=\sum_{d\mid g}
(1+\lfloor(x-1)/d\rfloor)(1+\lfloor(n-y)/d\rfloor).
$$

For fixed step $d$, choose the left and right extensions independently.
The number containing all three is $F(a,c;\gcd(b-a,c-b))$. Sum the three
pair counts and subtract twice the count containing all three to get
$P$. Write $\mathcal E$ for the three pairs. For $e\in\mathcal E$ let
$j_e$ count non-AP members containing $e$. Each non-AP member is counted
at least once. By the [pair bound](../pair-degree.md), $j_e\le n-2$.

The crude estimate $P+3(n-2)$ overcounts because some of those APs
would obstruct the non-AP members. Correct it by considering intervals.
For $e=\{x,y\}$ with $x<y$ and an interval $I$ containing $e$, put

$$
b_e(I)=\sum_{z\notin I} w(\gcd(y-x,|z-x|)),
$$

where $z$ ranges over the ground set and $w(m)$ is the largest number
of pairwise incomparable divisors of $m$ under divisibility. By the
[exterior point bound](../ANTICHAIN.md), if $j_e>b_e(I)$ then $I$
cannot be a member. Every member would otherwise have empty or AP
trace on $I$.

For an integer $j$ count intervals with $b_e(I)<j$ in two groups.

* $A_e(j)$ counts those containing all three points.
* $D_e(j)$ counts those containing just the two points in $e$.

Let $h$ be the number of absent intervals containing all three points.
Then $A_e(j_e)\le h$ for each $e$, and the absent intervals counted by
the $D_e$ are disjoint across pairs. Thus

$$
|\mathcal F|\le
P+\max_{0\le h\le a(n-c+1)}\left[
-h+\sum_{e\in\mathcal E}
\max_{\substack{0\le j\le n-2\\A_e(j)\le h}}
\big(j-D_e(j)\big)\right]. \tag{1}
$$

The single subtraction of $h$ is important. An interval missing from
all three lists of permitted members still frees only one place.

## Checking all orders

* For $3\le n\le9$ the script checks the full compatibility graph
  separately for every triple. An independent colour class can supply
  only one clique vertex. If the required number of classes leaves
  some vertices uncoloured, every larger clique must contain one of
  them. Branch on its first such vertex and recurse on its remaining
  neighbors with the bound reduced by one. This needs no matching
  lemma or restriction on the sizes of the intersections.
* For $10\le n\le49$ compute $P$ for every triple. Whenever the crude
  bound exceeds $H(n)$, test (1). All such tests occur at $n\le25$.
  The divisor widths needed for $m\le24$ are one when the divisors
  are a chain and two otherwise. In the latter case $m=p^a q$
  with distinct primes after reordering, and its divisors split into
  two chains. The script checks the range at the point of use.
* For $n\ge50$, at most three pairs are possible. At each step the AP
  members of length at least three occupy one residue class and have a
  common point on that line by pairwise intersection. On a line of $w$
  positions at most $\lfloor(w+1)^2/4\rfloor-3$ intervals of length
  at least three contain a given point when $w\ge3$. At an internal
  point remove the singleton and two pairs, and at an endpoint use
  $w-2$. Therefore
  $$
  |\mathcal F|\le3(n-2)+3+
  \sum_{2d\le n-1}\left(\left\lfloor
  \frac{(\lfloor(n-1)/d\rfloor+2)^2}{4}\right\rfloor-3\right).
  $$
  The script checks this through 127. For $n\ge128$, expand
  $(n/d+2)^2/4$, use $\sum_{d\ge1}d^{-2}\le5/3$ by telescoping
  $1/(d-1/2)-1/(d+1/2)$ from $d=2$, and the harmonic bound
  $1+\log n$. This gives at most
  $5n^2/12+n(9/2+\log n)$, below $H(n)$ since
  $(5+\log n)/n$ decreases and $\log128<5$.

Run **python3 -OB triangle.py** in this directory. The checked run
passed all three finite ranges. This is a computer-assisted argument
and depends on the two written pair estimates linked above.
