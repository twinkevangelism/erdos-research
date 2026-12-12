# Two disjoint transversal pairs

**Theorem for review.** Let $F$ consist of distinct subsets of $[n]$
whose pairwise intersections between distinct members are nonempty
arithmetic progressions (APs), allowing singletons and pairs. Suppose
$X,Y$ are **disjoint pairs** and each meets every member of $F$. Then
$$
 |F|\le H(n)-1=\binom n2.
$$
This holds even with a common point. Neither pair needs to belong to $F$.

**Consequence.** In any counterexample to this bound, the graph of
all two-point transversals is empty or a star, with isolated vertices
allowed. Indeed any two edges must meet. If two meet at $c$, any edge
avoiding $c$ would complete a triangle, ruled out by the
[three-point theorem](TRIANGLE.md). In the nonstarred case its leaves
are exactly the intersection of all members missing $c$. If there are
at least two leaves their differences must have gcd greater than one,
by the [interval theorem](../INTERVAL.md).

## The bound as a matching

Call the four pairs in $X\times Y$ cross pairs, identifying each with
its unordered pair of entries. Every member contains a cross pair.
There are at most two pair members, since the four candidates split
into two disjoint-edge matchings and each matching allows at most one.

Assign each non-AP member to any cross pair $e$ in it. The numbers
$j_e$ assigned are each at most $n-2$ by the
[pair theorem](../pair-degree.md). Think of these counts as using the
first $j_e$ of $n-2$ numbered places at $e$. Count every candidate
interval of length at least three meeting both $X,Y$ as one more place.

For $e=\{x,y\}$ with $x<y$ and an interval $I$ containing $e$, put
$$
 b_e(I)=\sum_{z\in[n]\setminus I} w(\gcd(y-x,|z-x|)),
$$
where $w(g)$ is the largest size of an antichain of divisors of $g$
under divisibility. By the [exterior bound](../ANTICHAIN.md), if
$I\in F$ then $j_e\le b_e(I)$. Join place $(e,j)$ to $I$ whenever
$e\subset I$ and $j>b_e(I)$. At least one endpoint of each edge is
unused. **Any matching saves its size** in the upper bound. This
avoids subtracting the same missing interval for several pairs. The
argument works for any prescribed collection of pairs covering all
non-AP members by containment, using only candidate intervals actually
counted in the upper bound.

## Counting the candidate APs

For a point set $S$ of size at least two with extremes $u,v$ and
gcd of differences $g$, the number of APs containing $S$ is
$$
 C(S)=\sum_{d\mid g}(1+\lfloor (u-1)/d\rfloor)
                      (1+\lfloor(n-v)/d\rfloor).
$$
For each allowed step, extend left and right independently. Put
$D=X\cup Y$. The number of APs meeting both pairs is
$$
 P=\sum_{e\in X\times Y} C(e)
   -\sum_{S\subset D,\ |S|=3} C(S)+C(D).
$$
An AP hitting both pairs in two, three or four points of $D$ receives
weight $1$, $2-1$ or $4-4+1$. Every other AP has weight zero.

Of these candidates remove two from the allowance for pairs. For each
step $d\ge2$ count the APs of length at least three in each residue
class separately. Only one residue class per step can occur by pairwise
intersection. Subtract the sum $R$ of the counts outside a largest
class at each step. This subtraction uses no step-one intervals.
For any matching of size $m$ as above we have
$$
 |F|\le P-2-R+4(n-2)-m.
$$

## Saving the last unit

The numerical checks for orders from 14 onward give $H(n)$ with
an allowance for two pair members. If there is at most one pair
member, reduce this allowance to one. The matching and residue
corrections involve only lengths at least three, so the upper bound
decreases by one.

Otherwise there are two pair members. They meet, so after exchanging
the roles of $X,Y$ if needed they are $\{x,y_1\},\{x,y_2\}$ with
$x\in X$ and $Y=\{y_1,y_2\}$. Adjoin $Y$. It is new since it misses
$X$, and it meets every original member in one or two terms. The
enlarged family satisfies the [triangle theorem](TRIANGLE.md) because
the three pairs on $x,y_1,y_2$ are members. It therefore has size at
most $H(n)$, giving the desired sharper bound for the original family.

## Coverage and checks

The search plan was to scan all four-point subsets and three pairings
in increasing order, first bounding the APs and four non-AP counts,
then matching when needed. The initial arithmetic bound without the
residue restriction was insufficient, including at order 61. The
residue subtraction resolves the remaining cases. We use a separate
direct check at small orders and the step sum below to truncate the
finite range. The exploratory budget was ten minutes per sweep.

* **$4\le n\le13$.** [disjoint_small.cpp](disjoint_small.cpp) builds
  the graph on subsets as bit masks, with an edge precisely for a
  nonempty AP intersection between distinct sets. Restrict to sets
  hitting both transversal pairs. In increasing mask order greedily
  take an independent colour class, remove it and repeat. All 6,006
  choices were covered in at most $H(n)-1$ classes per choice. Each
  class contains at most one member of $F$. As an independent control,
  using the earlier cap $H(n)$, starting the order loop at 14 and
  setting the constant limit to 15
  also passed all 7,098 choices at orders 14 and 15.
* **$14\le n\le61$.** [disjoint.cpp](disjoint.cpp) tests the bound
  above. All 19,407,000 pairings were checked. Of these 251,061 required
  the residue calculation and 116,293 reached matching. At fixed step
  and first point the least possible last point is the maximum of the
  third term and the first reachable points of $X,Y$. Count all last
  points from there by the step. The program enumerates divisor
  antichains directly through 30, sufficient because three distinct
  points in a residue modulo $g$ span at least $2g$. It verifies that
  the returned edges exist and share no endpoints. It never needs a
  claim that the matching is maximum.
* **$62\le n<160$.** The second program checks
  $$
  2+4(n-2)+\sum_{2d<n}
    \left(\left\lfloor(\lfloor(n-1)/d\rfloor+2)^2/4\right\rfloor-3\right)
  \le H(n).
  $$
  Indeed at each step the APs of length at least three are intersecting
  intervals on one residue line, so have a common term. The summand
  bounds their number as in [the three-point proof](TRIANGLE.md).
* **$n\ge160$.** Bound the summand by $n^2/(4d^2)+n/d$, use
  $\sum_{d\ge1}d^{-2}\le5/3$ and $\sum_{d\le n}1/d\le1+\log n$.
  The left side is at most $5n^2/12+n(5+\log n)$, less than $H(n)$
  since $n/12-\log n-11/2$ is positive at 160 and increasing.

Run in this directory with a C++20 compiler.

~~~sh
g++ -std=c++20 -O3 -Wall -Wextra -pedantic -D_GLIBCXX_ASSERTIONS disjoint_small.cpp -o disjoint_small
g++ -std=c++20 -O3 -Wall -Wextra -pedantic -D_GLIBCXX_ASSERTIONS disjoint.cpp -o disjoint
./disjoint_small
./disjoint
~~~

Both deterministic single-thread checks completed with GCC 16.2.0 in
about 3.6 and 18.2 seconds respectively, excluding compilation. The
extended graph control took about 54 seconds. There were no timeouts.
This is a computer-assisted argument, independent of the order-specific
certificates for unrestricted families.

For a separate check of the AP counting formulas run
**python3 -OB audit_disjoint.py**. This enumerates progressions by
endpoints and step divisors, comparing the raw count and all relevant
residue frequencies on 18,564 pairings from orders 4 through 16.
