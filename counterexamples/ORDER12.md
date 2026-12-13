# WOWII 199 at order 12

**Computational result for review.** We found no connected simple graph
on 12 vertices without a Hamiltonian path whose largest induced tree has
at most $\kappa(G)+2$ vertices. The reduction below explains coverage.
The [earlier report](https://github.com/google-deepmind/formal-conjectures/issues/8744)
covers all orders through 11 and the order-12 case with no induced tree
on five vertices. The present order-12 calculation does not use those counts.
It does not establish the unrestricted [conjecture](https://github.com/google-deepmind/formal-conjectures/blob/8d74a57aadafa82413b97f04af34c2b363427eef/FormalConjectures/WrittenOnTheWallII/GraphConjecture199.lean)
or the corresponding order for WOWII 189.

## Why the search can start with an independent set

Let $k=\kappa(G)$. If $G$ has no spanning path it has an independent set
of size at least $k+2$. Here is the Chvátal–Erdős argument in this case.
Add a universal vertex. The new graph is at least $(k+1)$-connected
and has no spanning cycle, since removing the new vertex from such a
cycle gives a spanning path. Take a longest cycle $C$. It has length
at least $k+2$ since an endpoint of a longest path has at least $k+1$
neighbors, all on the path, and the farthest closes a cycle.

A component off $C$ has at least $k+1$ attachment vertices on $C$.
Otherwise deleting the attachments separates that component from a
remaining cycle vertex. No two attachments are consecutive, since a
detour through the component would lengthen the cycle. Orient $C$.
The successors of the attachments form an independent set. Indeed if
the successors of $a,b$ were adjacent, go from $a$ through the component
to $b$, follow the cycle backwards to the successor of $a$, cross
to the successor of $b$, and continue forwards to $a$. This longer
cycle is impossible. No successor sees that component, so add one
vertex from it. The independent set cannot use the universal vertex.

Mark $r=k+2$ independent vertices as columns. The other $m=12-r$
vertices form rows. Every column has at least $k$ neighbors, all rows,
so $m\ge k$. Only $1\le k\le5$ can occur.

## Coverage of the search

1. **Incidence matrices.** A row meeting every column induces a star
   on $k+3$ vertices, so the all-ones mask is forbidden. Sort the
   masks in decreasing order, allowing repetition. Reject a partial
   matrix if too few rows remain for a column to reach degree $k$.
   Keep the lexicographically greatest sorted sequence under column
   permutations. This test is valid on prefixes. If a permutation
   improves a sorted prefix, the same permutation on the full sequence
   does at least as well on those positions after sorting all rows.
   Every orbit thus has a retained representative.
2. **Edges among rows.** For two rows with $d$ columns in their
   symmetric difference, an edge between them gives an induced tree
   on $d+2$ vertices using those columns as leaves. If nonadjacent
   with a common column, use that column as an intermediate vertex
   for a tree of size $d+3$. This forces or forbids some edges and
   can rule out a pair altogether. Enumerate all remaining choices,
   including choices between equal rows. Skip a row unable to reach
   degree $k$ even with all later neighbors.
3. **Induced trees.** Adding a row fixes all its incidences to earlier
   vertices. Test every $(k+3)$-set with that largest vertex for
   connectivity and exactly $k+2$ edges. A larger induced tree would
   contain one of the tested size by removing leaves. No later choice
   changes a tested subgraph.
4. **Spanning paths.** A bounded depth-first search can stop a branch
   early only by finding a spanning path using already fixed edges,
   including all cross edges. Such a path survives any completion.
   Failure or exhausting its visit budget never certifies nonexistence.
   At a leaf, reject graphs disconnected by some $k-1$ deletions.
   Any smaller separating set could be padded while retaining two
   vertices in distinct components. The resulting minimum connectivity
   check can allow graphs with higher connectivity, which only adds
   work. The last path test is exhaustive, starting at every vertex
   and recursively trying all unvisited neighbors.

## Replay and evidence

From the repository root run `python3 -BOO counterexamples/verify.py`.
It compiles both C++20 programs with GCC, runs the small checks and
compares the outputs with [the records](evidence/). Each subprocess has
a five-minute limit. The original runs used GCC 14.2.0, one thread,
`-O3 -Wall -Wextra -Wpedantic -Werror`, no seed. See the
[plan](PLAN.md), [search](independent.cpp) and [count audit](burnside.py).

| k | Matrix orbits | After pair test | Leaves before cut test | Final exact path tests | Seconds |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 835 | 223 | 360,925 | 0 | 6.323 |
| 2 | 10,571 | 1,614 | 650,240 | 223 | 12.823 |
| 3 | 20,403 | 2,168 | 5,542 | 403 | 9.083 |
| 4 | 287 | 153 | 0 | 0 | 0.033 |
| 5 | 0 | 0 | 0 | 0 | 0.005 |

All 626 final path tests found a spanning path. Leaves are counted with
multiplicity. The 32,096 orbits count cross matrices before pair pruning,
not graphs. At $k=5$ the columns would require every row to be full.

The independent Python count averages fixed matrices over permutations
of the row and column labels (Burnside's lemma). A row cycle of length
$a$ and a column cycle of length $b$ give $g=\gcd(a,b)$ cell orbits.
Selecting one orbit adds $a/g$ neighbors per column in that cycle.
Multiply the polynomials $(1+x^{a/g})^g$ over row cycles and count
degrees at least $k$ for each column cycle. Exclude full rows by
inclusion-exclusion on entire row cycles, adjusting the threshold by
the number of forced rows. All five totals agree. This check verifies
the initial counts only. The subsequent exclusions rely on the search
implementation and the argument above.

The first implementation without early path pruning also completed
$k=3,4,5$ with zero candidates, testing 13,308,888 and 1,210,812
completed assignments after cuts at $k=3,4$ respectively. To omit that
shortcut use `counterexamples/runs/independent 12 3 --no-shortcut`
after building. This is a check on the shortcut within the same engine.
The replay additionally compares smaller cases with and without it.
There is no Lean proof of the coverage or claim of priority.
