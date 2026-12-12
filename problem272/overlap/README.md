# Counting compatible sets together in Erdős #272

**Status.** The full conjecture remains open in this work. The proposed
maximum is $B(n)=1+\binom n2+\lfloor(n-1)/4\rfloor$. For families
with empty total intersection the stronger target is $H(n)=1+\binom n2$.
The work below is for review. It does not claim priority or full Lean
verification. See [the earlier index](../FRONTIER.md) for context.

**At order 16** the [unrestricted profile calculation](../PROFILE_REFINEMENT.md)
and the [trace search](../TRACE_SEARCH.md) give
$t(16)=124$. The construction has a common point.
The search excludes 125 without assuming a common point.

**Main results.** The count can be combined exactly when the sets
missing a chosen point are prescribed. We also obtain these restrictions
on a nonstarred family exceeding $H(n)$.

* Its [two-point transversals](DISJOINT.md), if any, all share one
  point. This follows by ruling out disjoint pairs and
  [triangles](TRIANGLE.md) at every order. At orders 14 through 17,
  [there can be at most one such pair](LEAVES.md).
* For $n\ge14$, at least one [non-AP must have four or more
  points](../TRIPLES.md). More generally one cannot choose a defective
  triple in each non-AP so that the triples meet pairwise and meet all
  AP members. The [common-point case](../TRANSVERSALS.md) is a step
  in this argument.

## Further exclusions

* [Prime gaps](../PRIME_GAP.md) rule out two transversals through one
  point with other endpoints a prime distance apart for $n\ge12$.
  There are also results for [chains of steps](../ALIGNED_CHAIN.md)
  with [one additional unaligned step](../ONE_UNALIGNED.md), including
  [the case without any aligned non-unit step](../ONLY_UNALIGNED.md).
* [At order 15](../PAIR8.md), a nonstarred family exceeding 106 with a
  two-point transversal cannot contain an eight-term AP in any member.
* [At order 16](../LARGE16.md), any family of size 125 would have
  [maximum member size at most ten](../ELEVEN.md), hence no intersection
  of length ten or more. It must also [cover at least four seven-term
  progressions](../KERNEL16.md). Each of at least four must have
  [all four required traces](../SPARSE16.md). A separate
  [adjacent pair bound](../ADJACENT16.md) limits further losses.
  No ten-term progression may itself be a member.
  These restrictions are intermediate steps in the exclusion of 125.
* For $n\ge50$, if all members missing one point are APs, the stronger
  bound holds [for every mixture of residues](../MIXED.md), with
  [a supplementary check for 50 to 73](../MIXED50.md). The proposed
  unrestricted bound [allows a further $\lfloor(n-1)/4\rfloor$
  exceptions](../EXCEPTIONS.md). For
  $n\ge14$ the [all aligned](../MAXIMAL_GCD.md) and
  [all unaligned](../UNALIGNED.md) cases already suffice. See also
  [the previous mixed case](../MIXED_WITNESSES.md).
* In a least counterexample at $n\ge15$, two members covering all
  points [overlap in fewer than five sixths of them](../COVER-SIX.md).
  The members of size at least $15n/16$ must
  [collectively miss a point](../COVER-UNION.md).

## The simplest useful example

Take the numbers 1 through 5, centre 3 and a set $\{2,5\}$ missing
the centre. Include all five triples through 3 meeting $\{2,5\}$,
and also $\{1,3,4,5\}$. This works. The only triples in the list
contained in the extra set are $\{1,3,5\}$ and $\{3,4,5\}$, which are
evenly spaced. Other intersections are singletons or pairs.

There are six sets through 3 of size at least three, but only five pairs
outside 3 meeting $\{2,5\}$. Thus insisting on a distinct such pair
for every set fails. The [exact correction](../OMISSION_OBSTRUCTION.md)
recovers the extra place here. It works on arbitrary finite integer
supports for the joint count of all nonprogressions through the centre
and all three-term progressions through it. The [companion estimate](../OVERLAP.md)
explains the cost if a private pair is required.

## A joint count including longer progressions

Take any point $c$ of $[n]$. Fix a nonempty family $G$ of distinct
nonempty sets missing $c$ which already satisfy the pairwise condition.
A rooted row contains $c$. Determine the maximum $M(c,G)$ of the number
of rooted rows which can be added while preserving that condition.
An AP is an arithmetic progression, including one or two terms.

Let $I$ be the intersection of all members of $G$. Let $T$ consist of
the unordered pairs of different points outside $c$ that meet **every**
member of $G$. The baseline comprises

* the $|I|$ possible pair rows through $c$,
* the $|T|$ possible triples obtained by adjoining $c$ to pairs in $T$.

All are compatible with one another and with $G$. There can be no
singleton through $c$. The pair rows remain compatible with every
rooted row, regardless of size.

Call a pair $e\in T$ bad when $e\cup\{c\}$ is not an AP. A rooted
row $A$ of size at least four forbids precisely the baseline triples
on the bad pairs it contains. Indeed the only possible forbidden
intersection with a triple is that entire triple. Denote the set of
such pairs by $C(A)$. Rows of size at least four must themselves
intersect each member of $G$ in a nonempty AP.

We can simplify the search once more. If some $e\in C(A)$ has its
AP hull with $c$ missing from $A$, replace $A$ by $e\cup\{c\}$. Here
the hull runs from the smallest to the largest of the three points in
steps given by the gcd of their two gaps. Every AP containing the three
points contains the hull. Thus no other rooted row can contain $e$,
because its intersection with $A$ would have to contain that hull.
The replacement triple is new, meets every member of $G$ and meets all
other rooted rows in one or two points. Repeating leaves only rows whose
every pair in $C(A)$ has its full hull in $A$. Call this reduced list $L$.

The following identity is exact, with the maximum over subfamilies
$Y\subseteq L$ whose distinct rows meet in APs.

$$
\boxed{M(c,G)=|I|+|T|+\max_Y\left(|Y|-
\left|\bigcup_{A\in Y} C(A)\right|\right).}
$$

For the upper bound apply the replacements and then count which
triples remain possible. Conversely keep all pair rows and every
triple not in that union. They work with $Y$ and with $G$, so every
value on the right can be realized. Several large sets can block
the same triple. The union removes it exactly once.

This identity applies even if some added rows are APs and others are
not. For a fixed $G$ it maximizes over all rooted extensions, including
those with a common point, so it always bounds a nonstarred extension.
It is **not** a bound on $|G|$. When $G$ consists of just one set of
size at least two, the pair rows together with $G$ ensure empty total
intersection in the maximizing construction.

### How the computation uses the identity

Make a bipartite graph between large rows and forbidden triples.
A matching of size $m$ makes $|I|+|T|+|L|-m$ an upper bound because
each matched edge forbids taking both endpoints. A partial matching
already suffices to prune below a known maximum.

For a maximum matching, start at unmatched large rows and follow edges
to triples, then matched edges back to rows. Every reached triple is
matched, since otherwise there is an augmenting path. The reached rows
outnumber their neighboring triples by precisely $|L|-m$. If the
reached rows are compatible, they therefore realize the upper bound.
Otherwise choose a conflict among them. For a pivot row in a conflict,
branch by deleting it or deleting all rows incompatible with it.
Every compatible choice survives in at least one branch. The second
branch need not force the pivot. Both branches strictly shorten the
list.

## Computed sharp values on 15 and 16 points

For a fixed $k$ the following numbers maximize $M(c,\{B\})$ over
all centres and all $k$-element sets $B$ missing the centre. They count
**only the sets containing the centre**. The unrestricted family can
have additional sets missing the centre.

| Size of $B$ | 15 points | 16 points |
| ---: | ---: | ---: |
| 2 | 79 | 88 |
| 3 | 83 | 94 |
| 4 | 88 | 98 |
| 5 | 92 | 103 |
| 6 | 95 | 107 |
| 7 | 96 | 110 |
| 8 | 99 | 111 |
| 9 | 102 | 114 |
| 10 | 102 | 117 |
| 11 | 104 | 117 |
| 12 | 104 | 119 |
| 13 | 104 | 119 |
| 14 | 105 | 119 |
| 15 | — | 120 |

**Example.** A family of size 125 on 16 points containing a two-point
set would need at least $125-88=37$ members missing each point outside
that pair. This is a separate condition for each point. Adding the
37s would count the same members repeatedly. The proposed extremum
at order 16 is 124. Nothing here rules out 125 in general.

### Reproduce

Use a C++20 compiler and Python 3.10+ in this directory.

~~~sh
g++ -std=c++20 -O3 -Wall -Wextra centres.cpp -o centres
g++ -std=c++20 -O3 -Wall -Wextra verify.cpp -o verify
./verify < order15.txt
./verify < order16.txt
./centres 15 witness > fresh15.txt
./centres 16 witness > fresh16.txt
./verify < fresh15.txt
./verify < fresh16.txt
python3 -OB small.py ./centres
python3 -OB triangle.py
~~~

Each line of the saved data starts with the order, avoider size,
claimed maximum, one-based centre and avoider mask, then the masks
of the witnessing rooted rows. Bit $i$ denotes point $i+1$. The search
and verifier use reflection to take $c\le(n+1)/2$. The numerical
values can be checked without trusting a search log.

* [centres.cpp](centres.cpp) implements matching and branching. It
  enumerates large rooted rows, excluding a candidate if the avoider
  touches any defective pair. It reports the best result per size.
* [verify.cpp](verify.cpp) checks every witness directly and proves
  the upper bounds by a separate graph-colouring algorithm. It generates
  APs by expanding progressions. For a large row, each point in its
  trace on $B$ must occur together with $c$ and every other point of
  the row in a contained AP. This tests the same replacement criterion
  without using the gcd implementation. All remaining rows of size
  at least three form a graph with adjacency defined by AP intersection.
  A proper colouring bounds a clique by its number of colours. If some
  vertices are left uncoloured, every larger clique must contain one
  of them. Branch on its first such vertex, retaining the compatible
  remaining candidates. This check uses no matching.
* [small.py](small.py) checks orders 3 through 10 on the **unreduced**
  graph including pair rows, with every centre and no reflection.
  The checked run covered 8,832 choices of centre and avoider.
* At order 15 the second program verified 130,952 cases and made
  130,954 colouring calls. At order 16 it verified 262,016 cases and
  made 262,018 calls. Both runs also checked all lower witnesses.
  Only two cases at each order required branching in that verification.

## Direct test with several simultaneous restrictions

The [general solver](joint.py) accepts a list of compatible avoiders.
It computes the reduced list from the boxed formula and searches the
graph of compatible triples and large rows. It takes the intersection
of all AP supersets of a triple to construct its hull. Greedy independent
colour classes give an upper bound on the number of simultaneous rows.
The search returns a matching lower witness as actual set masks.
Its worst-case running time is exponential and the program allows
orders up to 16.

~~~sh
python3 -OB joint.py 16 8 5,10
python3 -OB joint.py 16 8 5,10 2,5,14
python3 -OB joint.py 16 8 5,10 2,5,14 2,10,13
~~~

Here the chosen point is 8. Each line adds one required set missing it.

| Sets required away from 8 | Baseline pairs and triples through 8 | Maximum through 8 | Minimum missing 8 if total size is 125 |
| --- | ---: | ---: | ---: |
| $\{5,10\}$ | 29 | 88 | 37 |
| Also $\{2,5,14\}$ | 17 | 63 | 62 |
| Also $\{2,10,13\}$ | 5 | 52 | 73 |

Each upper bound was already attained by a witness at the first greedy
colour bound and all three witnesses had empty total intersection after
adjoining the required sets. These are **three specified configurations**.
The second and third lines are not bounds for arbitrary avoiders with
the same sizes. The exhaustive one-avoider computation is separate.

## Where the proof still needs work

The key open step is to bound the number of avoiders **together**
with the rooted count. For fixed $G$ write $g=|G|$. To prove the
unrestricted formula it would suffice to find, in any hypothetical
counterexample, a centre where the net gain in the box is at most
$B(n)-g-|I|-|T|$. Taking just one avoider to get an upper bound on the
rooted part forgets the simultaneous restrictions of the others.

The next useful test is to start with a small subset of the avoiders,
add witnesses that block the most currently allowed triples, and repeat.
For each subset the boxed bound is valid for the full rooted part. A
bound below the target closes that branch only if there is also a valid
upper bound on the number of avoiders still possible. The programs above optimize a specified list
and exhaustively test one avoider at orders 15 and 16. The missing argument is a uniform
bound over all possible lists at arbitrary order.

## Related reductions in this patch

* [Three-point case](TRIANGLE.md) proves the stronger bound when every
  member contains at least two of three fixed points. Its argument
  [assigns some rows to points outside an interval](../ANTICHAIN.md)
  to measure which intervals must be absent.
* [Long progression](../TRACE.md) gives a sufficient linear threshold
  of $q\ge256(n-q)$ with $q<n$.
* [Replacement by triples](../TRANSVERSALS.md) uses [the aligned
  case](../ALIGNED.md) as a lemma. Run both accompanying C++ checks
  from the parent directory.
* [Seven-term witnesses](../residual/SPARSE.md) refines the earlier
  signed-rank test. Two examples show why its safeguard is needed.
* From the parent directory run **python3 -OB check_omission_obstruction.py**
  for the exact correction and **python3 -OB residual/check_sparse.py**
  for the seven-term examples. The correction passed 4,113 small tests,
  and the seven-term check covered all 49 possible AP or empty traces.
