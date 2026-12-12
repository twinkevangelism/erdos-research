# Erdős 272 on 15 points with a large member

**The maximum is 106** among families of distinct subsets of [15] with empty
total intersection, nonempty arithmetic progression (AP) intersections between
distinct members, and at least one member of size 10 or larger. This is a
computer-assisted result. The case where all members have size at most 9
remains open in this calculation.

## Witness and reduction

Take all pairs and triples through 8, along with [15] minus 8. This
complement construction, attributed to Alp Albayrak in the parent report,
has 14 + 91 + 1 = 106 members. Distinct members intersect in one or two
points and no point occurs everywhere. The driver checks all 5,565 pairs.

If a larger family exists, keep a large member, retain a member avoiding
each of the 15 points and pad with distinct original members to size 107.
The resulting family still satisfies all the hypotheses. A singleton would
force a common point, and the empty set would violate nonempty intersection.
The search therefore allows every member of size at least two.

## Direct check of the fixed-centre bound

For a fixed point x, consider the members through x of size at least three.
Use one label per unordered pair of other points, giving 91 labels. For each
non-AP member S choose a pair {a,b} in S minus x for which no AP contained
in S includes x, a and b. The function check in star15.py tests that such a
choice exists for every eligible S. No other member through x can use both
a and b since its intersection with S would be a forbidden AP.

For every AP through x of size at least three, try to match the AP to
one of its pairs outside x, with no reused label. The program constructs
and checks a matching leaving at most floor(min(x−1,15−x)/2) unmatched.
A maximum matching theorem is unnecessary. Matched APs in the family use
distinct labels and cannot collide with the chosen non-AP labels by the
intersection argument. Unmatched APs get individual extra labels. Thus the
number of members through x of size at least three is at most

    91 + floor(min(x−1,15−x)/2).

This directly checks the required instance of the fixed-centre estimate.
The parent STAR.md gives the general argument following Yang.

Suppose q chosen members avoid x, with intersection I. When q is zero take
I to be the 14 other points. If all future members contain x, every pair
member {x,y} requires y in I. The final family then has size at most

    q + |I| + 91 + floor(min(x−1,15−x)/2).

Whenever this value is less than 107 another member avoiding x is mandatory.
The replay recomputes this condition from the actual chosen masks.

## Coverage and certificate

The graph has one vertex per allowed subset. Two different vertices
are adjacent when their intersection has constant consecutive gaps and
is nonempty. Bit i represents point i+1. The 4,944 possible large members
serve as roots. First list the 1,340 large masks containing any seven-term
AP, then the remaining large masks. Within each group sort by decreasing
size then increasing integer mask. Assign every smaller mask rank 4,944.

Choose the orientation of a family or its reflection whose earliest root
has lesser rank, allowing ties. Reflection preserves the AP condition.
For rank r skip a root reflecting to a smaller rank. Any other member of a
family assigned here must be adjacent to the root, have rank greater than
r, and have reflected rank at least r. The last inequality permits ties.
There are 2,501 tested roots and 2,443 reflections. The complete search
uses no assumption that a long AP is covered.

The streams use the parent certificate format extended with an additional
branch rule. Each tested root begins with a permutation of all permitted
candidate masks in little-endian uint16. The replay derives the candidate
set independently and verifies the permutation. Then one byte per node
appears in preorder. Write h for the number of further vertices needed.

- Tag 0 verifies fewer than h candidates.
- Tag 1 verifies that h−1 greedy independent classes cover the candidates.
- Tag 2 branches on candidates left after constructing those h−1 classes.
  A clique of size h uses at least one leftover vertex.
- Tag 3 verifies that a point remains common to the chosen and all possible
  further members, or to the chosen members alone once h is zero.
- Tags 4 to 18 branch on candidates missing the indicated common point.
- Tags 19 to 33 apply the fixed-centre bound above to the indicated point
  and branch on all candidates missing it. An empty branch set closes
  the node. In both tag ranges the first tag refers to point 1.

Each branch list is processed in decreasing permutation index. Delete the
processed vertices, then recurse on the remaining neighbors of the current
vertex. This partitions completions by the first chosen branch vertex and
retains all eligible vertices outside the branch list. The checker rejects
a target-size family without a common point, premature EOF and trailing
data. It uses no functions imported from the generator.

| Inclusive ranks | Tested | Reflected | Tree nodes |
| --- | ---: | ---: | ---: |
| 0–1339 | 684 | 656 | 3,526,256 |
| 1340–3199 | 1,237 | 623 | 1,109,109 |
| 3200–4943 | 580 | 1,164 | 696,976 |
| Total | 2,501 | 2,443 | 5,332,341 |

## Reproduce

From this directory use Python 3.10+ and a C++20 compiler named g++ or set
CXX to its executable. Python uses only the standard library.

~~~sh
python3 -OB verify.py --quick
python3 -OB verify.py
python3 -OB verify.py --regenerate
~~~

Quick mode checks the witness, fixed-centre bound, ledger labels, slice
totals and hashes of decompressed data. Default mode also replays all
trees in order. Regeneration additionally reruns the search and compares
the raw bytes. These modes are cumulative. Allow several minutes for full
replay and longer for regeneration.

The 12 December 2026 run used Windows x86-64, MinGW GCC 16.2.0 with
-std=c++20 -O3 -march=native, Python 3.12, and at most three concurrent
single-threaded jobs. No random seeds are used. The recorded search uses
reverse local degree ties. Both C++ files adapt problem272/core.cpp
and problem272/replay.cpp. The first 392 roots predate the new branch
rule and the generator preserves that choice. The three streams were
assembled from completed ranges and each passed standalone replay.
The full packaged regeneration mode ran again on 12 December and passed in
407 seconds of wall time, including the witness and centre checks, archive
integrity, independent replay and byte comparison of all three streams.

The early pilot at rank 392 stopped after 100 seconds. A later
869–1339 run stopped at 1108 after 180 seconds. Only its complete
869–1019 prefix is included, followed by a completed 1020–1339 run.
Separate exploratory searches on the smaller covered roots stopped at the
first seven-point mask and the fifth nine-point mask in their respective
ranges. These probes are outside this certificate and do not support
an exclusion of families with all members of size at most nine.

The unrestricted 15-point value 109 has prior reports described in
the parent SOURCES.md. This calculation addresses a different condition.
It is a finite computational exclusion with a written argument and
independently replayable evidence. It does not formalize the numerical
claim in Lean or establish priority.
