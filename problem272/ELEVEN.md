# Excluding every eleven-point member at order 16

**Computer-assisted claim.** In any family of at least 125 distinct
subsets of $[16]$ whose distinct members intersect in a nonempty
arithmetic progression (AP), every member has size at most ten.
Singletons and pairs count as APs. Thus every pairwise intersection
has at most nine terms. The case where the largest member has size
ten remains open here.

Use the [previous calculation](LARGE16.md) to exclude members of
sizes 12 through 16. The present step does not use its separate
exclusions of eleven-term APs and ten-term intersections. By the
[fixed-centre theorem](STAR.md), a common point gives at most 124
members. Suppose a family of at least 125 members contains an
eleven-point set. Reflect if necessary so that a smallest eleven-point
mask among all such members and their reflections is a member $A$.
Keep $A$, one member avoiding each point and enough other rows to
retain 125. No singleton occurs.

The additional mode of [the verifier](large16check.cpp) takes $A$ as
the sole prescribed member. Every other row has size two through
eleven and must meet $A$ in a nonempty AP. Another eleven-point row
and its reflection must both have masks at least $A$. All candidates
meeting these requirements are passed to exactly the same clique
search with omission bounds as in stages 16 through 12 of the previous
calculation. This time the stage size is eleven. Reflection on 16
points fixes no odd-size mask, giving $\binom{16}{11}/2=2,184$ roots.

Run the default verification as in the previous note, and the extra
stage from the same directory.

~~~sh
g++ -std=c++20 -O3 -march=native -Wall -Wextra -pedantic large16check.cpp -o large16check
./large16check
./large16check --eleven
~~~

The extra stage excluded all 2,184 roots, visiting 2,793,371 search
nodes with at most 4,244 candidates per root. The initial sweep took
about 279 seconds on one thread with MinGW GCC 16.2.0 on Windows
x86-64. The stage has no timeout or node cutoff. This is a finite
C++ calculation with no Lean verification or claim of priority.
