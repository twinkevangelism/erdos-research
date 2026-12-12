# Unrestricted clique search at orders 9 through 13

**The search independently reproduces the unrestricted values
39, 48, 58, 69 and 82 at orders 9 through 13.** See the accompanying
source review for earlier results. At order 13, the solver found an
82-member family and excluded an 83-member family by searching all
4,159 representative roots. Reflection accounts for 4,032 further roots.
The graph has 8,191 vertices and 11,707,547 edges. This finite upper
bound depends on the external C++ computation.

The unrestricted search has no lower bound on set size beyond nonemptiness,
no limit on the length of an intersection, and no common-point hypothesis.
The empty set can only occur in a family of at most one member.

## Coverage

Encode a nonempty subset of [n] by an integer from 1 to 2^n−1 with bit
i−1 for i. Two different vertices are adjacent exactly when their bitwise
AND has at least one set bit and the successive set-bit indices have
constant gaps. The test accepts one or two set bits. Thus a family of
at least k members supplies a k-clique, and a k-clique suffices.

The graph receives a total order by repeatedly removing a vertex of least
remaining degree. Break ties by greatest cardinality and then least mask.
Rank 0 is removed first. Internally, bit indices run in the opposite order.
Each clique has a unique first vertex. At that root only later neighbors
can extend it. The root's candidate count therefore bounds the number
of vertices that can be added there.

The second pass uses the optional `reflect` flag. The reflection R maps
i to n+1−i and preserves adjacency. Keep the orientation of a clique F
for which the first rank in F is at most the first rank in R(F).
Consequently at a root r we can skip the root if its own reflection
precedes r and discard any candidate whose reflection precedes r.
Both orientations can survive a tie. A completed chunk in this mode
only excludes cliques in the retained orientation with first rank
in that chunk. Completion over **all** ranks rules out either
orientation. The flag also repeats minimum-degree ordering in each
retained neighborhood, breaking ties by larger global rank. These
ordering choices affect runtime only.

At a node needing d more vertices, fewer than d candidates suffice to
prune. Otherwise greedily form at most d−1 independent classes. Within
one class, repeatedly take the lowest available bit index, deleting
the vertex and its neighbors from the pool for that class. A d-clique
must contain some vertex left uncolored. Branch on its first uncolored
vertex in increasing bit order, or decreasing order in the second pass.
A branch discards the previously tried uncolored vertices, then
intersects the other candidates, including the colored ones, with the
chosen vertex's neighborhood. Every candidate extension has one such
first branch. Inductively the children cover every possible extension.
No branch is required when the coloring covers all candidates.
A timeout propagates to the root and never certifies it.

## Reproduction

The runs used GCC 14.2.0 (Debian 14.2.0-19), C++20 and Python 3.12.16 on
an AMD EPYC 9V74. All workers were deterministic single-thread processes,
with no random seed. Ranks are inclusive. CPU limits in seconds are
checked at roots and every 4,096 recursive calls. Use 0 for no limit.
A timeout is exit 2. A completed run or witness has exit 0. Check the
reported ranges and outcome before accepting any exclusion.

From the directory containing the source, with an empty directory
`evidence` available, the commands below reproduce the search. Use
separate output paths to retain archived logs. Timing fields vary.

```sh
g++ -O3 -march=native -std=c++20 -Wall -Wextra -pedantic clique.cpp -o clique
./clique 9 40 0 510 90 reflect > evidence/n9.log
./clique 10 49 0 1022 90 reflect > evidence/n10.log
./clique 11 59 0 2046 90 reflect > evidence/n11.log
./clique 12 70 0 4094 90 reflect > evidence/n12.log
./clique 13 83 0 4199 300 reflect > evidence/n13a.log
./clique 13 83 4200 5299 300 reflect > evidence/n13b.log
./clique 13 83 5300 8190 300 reflect > evidence/n13c.log
```

The three jobs at order 13 ran concurrently and visited 16,352,991
nodes in total. Every archived job completed within its time limit.

| n | Excluded size | Ranks | Calls | CPU seconds | Elapsed seconds |
|---:|---:|:---|---:|---:|---:|
| 9 | 40 | 0–510 | 3,088 | 0.051223 | 0.112727 |
| 10 | 49 | 0–1022 | 20,382 | 0.331584 | 0.744345 |
| 11 | 59 | 0–2046 | 176,367 | 2.75028 | 8.44644 |
| 12 | 70 | 0–4094 | 1,638,392 | 29.8759 | 58.4277 |
| 13 | 83 | 0–4199 | 4,785,876 | 135.335 | 199.61 |
| 13 | 83 | 4200–5299 | 5,403,371 | 167.51 | 234.457 |
| 13 | 83 | 5300–8190 | 6,163,744 | 162.036 | 236.197 |

The initial pass used no symmetry. Its order-12 run with command
`./clique 12 70 0 4094 200` reached the CPU limit during rank 2650,
covering ranks 0–2649. A restart with `./clique 12 70 2650 4094 80`
covered 2650–4094. These pilot results are unnecessary for the table,
which uses fresh runs of the final source throughout.

## Controls and independent checks

```sh
for row in "9 39 96" "10 48 231" "11 58 566" "12 69 1482" "13 82 3547"
do
    set -- $row
    ./clique "$1" "$2" "$3" "$3" 15 reflect
done > evidence/positive.log
python3 -O check_lower.py evidence/positive.log > evidence/lower-check.log
for n in 9 10 11 12 13
do
    python3 -O audit_clique.py "$n" evidence/n"$n"*.log
done > evidence/audit.log
```

The positive controls ask for one fewer member at a single root selected
from the known construction. To select a root at order n, restrict the
82-member example to sets contained in the interval [i+1, i+n] for
i = floor((13−n)/2), translate by −i, and take the earlier first rank
of this family and its reflection. Only the rank is supplied to the
solver. `check_lower.py` imports the independent set-based checker
from `checker.py` and tests all distinct pairs of every emitted witness.

`audit_clique.py` generates APs directly from starts and steps. Its
predicted edge count sums (3^(n−s)−1)/2 over nonempty APs of length s.
For a fixed intersection the outside points may occur on either side or
neither, one equal pair must be removed, and each unordered pair has two
orders. The audit checks each log's bounds and completion, the whole
permutation of masks, every reflection skip, and every initial candidate
count. Any total order suffices for coverage, so it uses the recorded
permutation. It replays every tree at order 9 using Python integers and
checks the same visit counts. At larger orders it replays the first
searched root in each quarter and a root with the largest search tree.
These larger-order replays are spot checks. The upper bounds depend on
the C++ enumeration.
