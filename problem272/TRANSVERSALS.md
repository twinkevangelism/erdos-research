# Replacing nonprogressions by triples

**Theorem for review.** Let $n\ge14$ and let $F$ consist of distinct
subsets of $[n]$ with empty total intersection. Every two different
members intersect in a nonempty arithmetic progression (AP), allowing
one or two terms. Fix $c$. Assume every member missing $c$ is an AP.
These members are called avoiders and may have arbitrary residues,
steps and locations. Suppose each non-AP member $S$ contains points
$x,y$ different from one another and from $c$ such that

* the smallest AP containing $c,x,y$ is not contained in $S$, and
* $\{x,y\}$ meets every avoider.

Then $|F|\le H(n)=1+\binom n2$.

In particular this proves the nonstarred bound whenever all non-AP
members are triples through one point. No restriction is needed on
the AP members in this special case. This extends [the aligned
argument](ALIGNED.md) and uses [transversals.cpp](transversals.cpp)
for additional finite inequalities and matching checks.

## The replacement

We may suppose $F$ has at least two members, so no empty sets or
singletons occur. Replace each non-AP member by the triple
$\{c,x,y\}$ in the hypotheses. No other original member can contain
this triple, since the intersection would be an AP containing it and
therefore its entire gcd hull. Thus the new triples are distinct,
are non-APs, and meet every other member containing $c$ in one or two
terms. Each also meets every avoider in one or two terms. The total
intersection stays empty because every replacement is a subset.
Henceforth work with the replaced family.

Write $k$ for the least size of an avoider. An avoider exists since
the total intersection is empty.

## Long avoiders, $k\ge6$

Translate $c$ to zero in $[-A,B]$. At each step $d$ keep the notation
$a=\lfloor A/d\rfloor$, $b=\lfloor B/d\rfloor$, $N=a+b$, $K$ from
[the aligned argument](ALIGNED.md). Count AP members other than rooted
pairs by their steps, and the non-AP triples by the gcd of their two
nonzero offsets. The step budget $K$ counts the nonzero pairs of this
gcd. Write $m=A+B=n-1$.

All AP members of a fixed step have one residue by intersection.
Call a step unaligned when this residue is nonzero. If there are no
such steps the aligned result applies. Otherwise there are at most
$\lfloor m/2\rfloor+1$ rooted pair members, since each must meet one
fixed unaligned AP, of step at least two.

At an unaligned step $d$ no triple selected at gcd $d$ is possible.
Its two offsets are multiples of $d$ and hence miss the unaligned
avoider. The AP members of this step all have size at least six and
are intervals on a line of at most $w=N+2$ points. They contain a
common term since pairwise intersecting intervals have a common point.
Their count is at most
$$
 T(w-5)-T(\lfloor(w-1)/2\rfloor-5)-T(\lfloor w/2\rfloor-5),
 \qquad T(u)=\binom{u+1}2\ \ (u>0),\quad T(u)=0\ \ (u\le0).
$$
Indeed subtract the intervals lying strictly on either side of the
common point. The balanced split maximizes this expression by convexity.

This bound is at most $K$. The routine **long_checks** verifies it
directly for every split with $N\le80$, and with the sieve lower bound
$C(N)$ from ALIGNED.md for $81\le N<500$. For $N\ge500$, even the
count of all intervals containing a specified term is at most
$(N+3)^2/4$, less than
$27N^2/100-N(1+\log N)/2\le C(N)$ by the same sieve.
The comparison holds at 500 and the margin increases thereafter.

It remains to consider steps through zero.

* If none has an avoider, the [starred count](STAR.md) gives total
  excess over the corresponding step budgets at most $\lfloor m/4\rfloor$.
  Indeed at each step the non-AP triples use their private bad pairs
  and the rooted APs use the other primitive resources, with a possible
  unit excess only if $2d\le\min(A,B)$. Adding the rooted pair members
  gives at most $m+1$ above the sum of step budgets.
* Otherwise all aligned avoiders lie on one side by intersection.
  Reflect so they are positive. Take $P$ to be the greatest step among
  these aligned avoiders only. If $P\ge2$ the local counts and summation
  of ALIGNED.md apply without change. They use just the aligned avoiders
  and the requirement that the selected pairs meet them. In particular
  the bound on rooted pairs by $\lfloor B/P\rfloor$ still holds. Each
  unaligned step contributes no positive excess as proved above.
* If $P=1$, all aligned steps other than one have no positive excess,
  by the spare negative pair in ALIGNED.md. At step one the local
  bound (1) there is at most 23. This follows from the two cases
  $t<R$ and $t\ge R$ there, using $g(u)\le23$ for all $u$.
  The latter inequality follows from the same analytic estimate
  for $u\ge500$ and the finite check below it. For $m\ge46$ the rooted
  pair allowance plus 23 is at most $m+1$. For $13\le m<46$ the
  routine **long_checks** checks (1) directly for $p=1$, adding
  $\lfloor m/2\rfloor+1$ for rooted pairs.

The step budgets sum to $\binom m2$. This proves the claimed bound in
the long case.

## Short avoiders, $2\le k\le5$

Fix an avoider $J$ of length $k$. The number of non-AP triples is at
most $\binom{n-1}2-\binom{n-1-k}2$, since their pairs meet $J$. The
[global AP count](STRADDLING.md#first-count-using-a-short-avoider)
bounds the number of AP members by
$$
 A(n)=n-1+\sum_{2d<n}
 \left(\left\lfloor(\lfloor(n-1)/d\rfloor+2)^2/4\right\rfloor-3\right).
$$
For $n\ge500$ even $5n+A(n)\le H(n)$, by the elementary bound
$A(n)\le5n^2/12+n(\log n+3)$ proved there. The verifier applies the
integer estimate below 500 and handles the remaining cases as follows.

Use zero-based point indices and reflect to put $c$ in the left half.
Enumerate every $J$ missing $c$. There is an integer $w$ in the real
interval hull of every member of the replaced family, because those
hulls are pairwise intersecting closed intervals with integer endpoints.
It suffices to check $\min J\le w\le\max J$. This does not assume the
members themselves contain $w$.

1. Enumerate the possible non-AP triples through $c$ meeting $J$.
   Before fixing $w$ the count is obtained by excluding good pairs
   making an AP with $c$. At each step all AP members meet $J$,
   so only residues represented by $J$ are needed. For each such
   line count the intervals meeting $J$ and having size at least
   two if containing $c$ and at least $k$ otherwise. Count them by
   integer hull point $w$ using a difference array. For fixed left
   endpoint all right endpoints from the first feasible one onwards
   work. Take the maximum over residues for each step, then sum.
2. If the combined bound is too large, keep only the triples whose
   hull contains $w$. Form a list of the step-one AP candidates,
   removing the previous step-one allowance. Match incompatible
   pairs between the two lists. Each disjoint matched pair reduces
   the combined upper bound by one. The routine **upper** uses
   augmenting paths and can then pair unused APs with one another.
   It needs no assertion of maximum matching. Matched candidates
   cannot both occur, by the exact test of whether their intersection
   is a nonempty AP.
3. When needed, repeat the comparison replacing the first five step
   allowances at once. There is a common integer residue $q$ modulo
   60 consistent with every AP member of step $d$, in the sense that
   its first point is $q$ modulo $\gcd(d,60)$. Indeed all step
   congruences are pairwise consistent by actual intersection. For
   each prime power in 60 choose the residue from a member imposing
   the strongest condition on that prime, completing arbitrarily
   if needed, then combine by the Chinese remainder theorem. Test
   every $q$ compatible with $J$. For each of steps one through
   five this determines a unique residue, so one can list all
   candidates of these steps together.
4. For any remaining case list all candidate APs, using the same
   congruence filter even for steps above five. The empty total
   intersection guarantees a member $U$ missing $w$. Enumerate it
   from the AP and triple lists, keep it and all candidates compatible
   with it, then repeat the disjoint conflict count on these lists.

These tests bound family cardinality, without claiming that all
candidates can coexist. Array sizes and mask limits have explicit
failure checks.

## Reproduction

Run the [aligned check](ALIGNED.md#reproduction) as well as

~~~sh
g++ -std=c++20 -O3 -Wall -Wextra -D_GLIBCXX_ASSERTIONS transversals.cpp -o transversals
./transversals
~~~

The run with GCC 16.2.0 returned

~~~text
Shortest avoiders 1700216, through order 85
Matching cases 265751, through order 49
Residue checks 9858, through order 25
Witness checks 2886
~~~

These are tests of the indicated inequalities and candidate lists.
The argument leaves open the case where no such centre and private
pairs exist. In particular a pair assigned by a general matching
need not be defective or meet all avoiders.
