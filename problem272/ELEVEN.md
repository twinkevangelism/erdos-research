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

## Ten-term intervals

A ten-term AP on 16 points is an interval since any larger step
would have span at least 18. Its zero-based start is 0 through 6,
so reflection leaves four starts, 0 through 3. Test the interval
as a sole prescribed member, retaining 125 members as above. The
stage-10 filter of [LARGE16.md](LARGE16.md) still allows eleven-point
non-APs, a harmless enlargement of the candidate list. No condition
on the ordering of ten-point members is needed.

After compiling as above, run `./large16check --outer`. Each printed
line certifies one completed start, in increasing order. The first
three results, with counts cumulative from the beginning of this mode,
are

~~~text
Ten-term AP 0, cumulative nodes 1549856, largest list 6783
Ten-term AP 1, cumulative nodes 5701901, largest list 6783
Ten-term AP 2, cumulative nodes 6474006, largest list 6783
~~~

Thus starts 0, 1, 2, 4, 5 and 6 are excluded. These three lines suffice
for this part. The other start, 3, is checked separately by
[the centred profile search](TRACE_SEARCH.md). It excludes all 528
reflection classes. Therefore no family of size at least 125 on 16
points contains a ten-term AP as a member. This does not exclude
ten-element members that are not progressions. The centred search
uses KERNEL16.md and the preceding size-eleven exclusion only,
independently of the four-trace refinement in SPARSE16.md.
