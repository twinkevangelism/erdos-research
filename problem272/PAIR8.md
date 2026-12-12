# Transversal pairs and covered eight-term progressions on 15 points

**Computer-assisted claim.** Let $\mathcal F$ consist of distinct subsets
of $[15]$, with pairwise nonempty arithmetic progression (AP) intersections
and empty total intersection. One or two points count as an AP. Suppose
some two-element set $B$ meets every member, and some member contains
an eight-term AP. Then $|\mathcal F|\le106$.

A transversal need not be a member. Nor does the covered AP have to be
a member. In particular a hypothetical counterexample of size 107
with a two-point transversal has no covered eight-term AP. Cases with
only shorter APs or higher transversal number remain open here.

## Reduction to two prescribed members

Assume a counterexample. By the [large-member exclusion](order15/README.md)
and [nine-term AP exclusion](residual/README.md), every member has
size at most nine and no nine-term AP is a member. Adjoin $B$ if
absent. It meets every member in one or two points, so this preserves
the hypotheses. If an eight-term AP belongs to the family, take such
a member as $A$. Otherwise choose a nine-point member $A$ containing
an eight-term AP. In both cases $A\cap B\ne\varnothing$.

Keep $A,B$, one member avoiding each of the 15 points and enough other
members to obtain exactly 107. A singleton member would be a common
point. For every $S\ne A$ of size at least four containing $B$, and
each $z\in S\setminus B$, consider $T=B\cup\{z\}$. Its AP hull is
the progression from the smallest to the largest point in steps
given by the gcd of their differences from the smallest. Every AP
containing $T$ contains this hull, since its step divides that gcd.

If some point of the hull is absent from $S$, no other member contains $T$. Otherwise its intersection
with $S$ would be an AP containing the hull. Replace $S$ by $T$. This
is a new member, and it meets each remaining member in one or two
points since $B$ is a transversal. Shrinking a member preserves empty
total intersection. Neither prescribed member is changed. After
repetition, all rows of size at least four containing $B$, apart from
$A$, pass the hull test for every such $z$. This reduction never
creates an eight- or nine-term AP member.

## Finite search

The [verifier](pair8.cpp) encodes point $i$ by bit $i-1$. It enumerates
all ordered roles $A,B$ above, keeping only the lexicographically
smaller mask pair under reflection $i\mapsto16-i$, including ties.
It tests every possible remaining row of size 2 through 9 for a
nonempty AP intersection with $A$, for meeting $B$ and for the hull
test. It discards the two prescribed rows, nine-term APs and, when
$|A|=9$, eight-term APs. Two different remaining rows are adjacent
exactly when their intersection is a nonempty AP.

Starting with $A,B$, the search must add 105 mutually adjacent
vertices with empty final total intersection. At a node requiring $r$
more vertices it greedily builds $r-1$ independent colour classes.
Any $r$-clique uses an uncoloured vertex. Alternatively, for any
point still common to the chosen rows it must use some candidate
missing that point. The program switches to this second branching
set when it has at most 80 vertices, a heuristic that does not affect
exhaustiveness. For each vertex in the branching set in turn, it
deletes that vertex from the current candidates, recurses on its
remaining neighbours, and keeps the deletion for later siblings.
Every completion has a first selected vertex in that order. Cardinality,
colour exhaustion, an unavoidable common point and a nonempty final
intersection are the only reasons to reject a branch. No fixed-centre
bound is needed by this verifier.

| Owner | Root pairs | Search nodes | Largest candidate list |
|---|---:|---:|---:|
| Eight-term AP | 380 | 6,129,704 | 4,094 |
| Nine-point non-AP | 2,207 | 369,755 | 2,570 |

All 2,587 root pairs failed to extend. The two prerequisite exclusions
have separate replay procedures in the linked directories.

## Reproduce

From the directory containing this note, use a C++20 compiler.

~~~sh
g++ -std=c++20 -O3 -march=native -Wall -Wextra -pedantic pair8.cpp -o pair8
./pair8
~~~

The search has no timeout or node cutoff. The final line must report
**All roots excluded.** The program checks the root counts and the
candidate bitset capacity. The original run used MinGW GCC 16.2.0
on Windows x86-64 on a single thread. Allow several minutes. This is
a finite C++ calculation, with no Lean verification or claim of priority.

### Control run

The same 2,587 root pairs were also checked using the additional
omission bound in [the order-16 calculation](LARGE16.md), with 15
in place of 16, target 107 in place of 125 and 91 in place of 105.
In detail, for $q$ selected omissions of $p$ with intersection $I$
(use all 14 other points if $q=0$), at least

$$
\max\!\left(1,107-91-\lfloor\min(p-1,15-p)/2\rfloor-|I|\right)-q
$$

further omissions are necessary. As in that calculation, reject the
branch when too few candidates omit $p$, and allow branching on
any required omission set of at most 80 candidates, preferring
the smallest. The two stages again excluded all roots, with
6,093,057 and 369,721 nodes in about 176 seconds combined. This
checks sensitivity to the pruning and branching rules using the
same underlying clique algorithm.
