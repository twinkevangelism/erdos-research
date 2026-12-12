# Large members and intersections at order 16

**Computer-assisted claim.** In any family of at least 125 distinct
subsets of $[16]$ whose distinct members intersect in a nonempty
arithmetic progression (AP), every member has size at most 11, no
member contains an eleven-term AP and every intersection of distinct
members has at most nine terms. Singletons and pairs count as APs.

Thus $|\mathcal F|\le124$ if even one of these restrictions fails.
A ten-term progression may still be covered by a single member.
The calculation leaves open the unrestricted maximum at order 16.

## Root choices

A common point would give at most $1+\binom{16}{2}+3=124$ by the
[fixed-centre theorem](STAR.md). Hence a counterexample has empty
total intersection and no singleton member. We can retain one or two
specified members, one member avoiding each of the 16 points, and
enough others to reach exactly 125. We encode point $i$ by bit $i-1$
and write $R$ for reflection $i\mapsto17-i$.

1. For $k=16,15,14,13,12$ in turn, suppose the largest member has
   size $k$. Choose a size-$k$ member $A$ minimizing
   $\min(A,R(A))$ in mask order. Reflect the family if necessary so
   that $A\le R(A)$. Test every such root. Other size-$k$ members
   must have both masks at least $A$.
2. With all sizes now at most 11, a covered eleven-term AP must itself
   be a member. Repeat the same minimum and reflection rule restricted
   to eleven-term AP members, allowing all eleven-point non-APs.
3. Two remaining distinct members cannot share eleven points. If
   their intersection has ten points it is a ten-term AP $Q$.
   Each owner is either $Q$ itself or $Q$ plus one outside point,
   excluding eleven-term APs by the previous stage. For each of
   the seven possible $Q$, take every two different owners $A,B$.
   Sort each pair by mask and keep the lexicographically smaller of
   the pair and its sorted reflection, including ties. These are all
   possible roots for this stage. In particular this list allows
   *both* owners to be non-APs.

## Search and omission bound

Generate all other masks of allowed sizes (at least two), subject to
the restrictions for that stage, that intersect each root in a nonempty
AP. Two candidates are adjacent precisely when distinct and their
intersection is a nonempty AP. The program tests the AP property by
filling the interval between a mask's extremes in steps of the gcd of
the differences from its first point, treating singletons separately
and rejecting the empty mask. Thus a completion consists of a clique
in the remaining graph making 125 members in total, with empty total
intersection.

Fix a point $p$ and let $q$ selected members omit it. Write $I$ for
their intersection, or $[16]\setminus\{p\}$ if $q=0$. Each final
pair member through $p$ has its second point in $I$. Independently,
take only the final rows of size at least three containing $p$.
Adjoining the singleton and all 15 pairs through $p$ to those rows
preserves the intersection condition. By the fixed-centre theorem,
the number of those larger rows is at most
$105+\lfloor\min(p-1,16-p)/2\rfloor$.
Consequently the number of additional omissions of $p$ must be at
least

$$
\max\!\left(1,125-105-\lfloor\min(p-1,16-p)/2\rfloor-|I|\right)-q.
$$

The code uses zero-based coordinates for this formula. If too few
candidates miss any point, the branch fails. If at least one further
omission is required, the set of candidates missing that point is
an exhaustive branching set.

For a node needing $r$ more vertices, fewer than $r$ candidates
suffice to reject it. Otherwise greedily form $r-1$ independent
colour classes. A clique of size $r$ must contain an uncoloured
vertex. If all vertices are coloured the branch fails. Otherwise
branch on the uncoloured set, or use the omission set above when
one of size at most 80 is available. The cutoff and the reverse
minimum-degree ordering only affect speed. For each vertex in the
chosen branching set in turn, delete it, recurse on its remaining
neighbours and retain the deletion for later siblings. Each completion
has a first vertex in the branching set. The leaf test checks empty
total intersection.

## Results and replay

| Tested root type | Roots | Search nodes | Largest candidate list |
|---|---:|---:|---:|
| Size 16 | 1 | 1 | 313 |
| Size 15 | 8 | 18 | 551 |
| Size 14 | 64 | 5,411 | 948 |
| Size 13 | 280 | 19,360 | 1,600 |
| Size 12 | 924 | 127,867 | 2,619 |
| Eleven-term AP | 3 | 172,007 | 4,244 |
| Ten-term intersection | 41 | 575,312 | 4,004 |

None of the 1,321 roots extended to a counterexample. The only
mathematical input beyond the search is the fixed-centre theorem.
The verifier has no search limit and checks bitset capacity before use.

Run the [C++20 verifier](large16check.cpp) from this directory.

~~~sh
g++ -std=c++20 -O3 -march=native -Wall -Wextra -pedantic large16check.cpp -o large16check
./large16check
~~~

Compare the seven lines to the table and require **All roots excluded.**
The original run took about 45 seconds on one thread with MinGW
GCC 16.2.0 on Windows x86-64. This is a finite C++ calculation, with
no Lean verification or claim of priority.

### Control run

A second run enumerated APs directly (all starts, positive steps from 1
through 15 and every prefix fitting in the interval). It also replaced
$105+\lfloor\min(p-1,16-p)/2\rfloor$ by 108 for every point, and
allowed earlier equal-size candidates in stages 16 through 12 and
earlier eleven-term APs in stage 11. The restriction excluding
eleven-term AP members in stage 10 remained. These weaker cuts
again excluded every root. The node counts in table order were
1, 18, 5,749, 20,467, 145,679, 196,826 and 585,532. This cross-check
uses the same clique-search algorithm and took about 82 seconds.
