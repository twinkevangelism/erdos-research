# The unrestricted maximum on 16 points

**Computer-assisted proof for review.** For a family of distinct
subsets of $[16]$ require the intersection of each two different
members to be a nonempty arithmetic progression (AP), allowing one
or two terms. The largest possible size is

$$
\boxed{t(16)=124}.
$$

The [lower construction](PROFILE_REFINEMENT.md) has 124 members
through point 8. The direct check verifies every one of the 7,626
intersections. For the upper bound it suffices to exclude a family
of size 125, since any larger family contains one. We do so below
using the signed-rank profile method of
[Cameron-Lyons](https://github.com/Cameron-Lyons/formal-math-lab/blob/38106d72c9812c4edcfb8de714539c71d40d2506/erdos/272-ap-intersections/sixteen/notes/signed-rank.md),
the [four-trace bound](SPARSE16.md) and a finite clique search.

This gives one value of the function. It leaves open here whether
**every** maximizing family at 16 has a common point, as well as
the general formula. No priority claim or Lean verification of the
exact value is intended.

## Proof dependencies

1. [STAR.md](STAR.md) bounds families with a common point.
   [LARGE16.md](LARGE16.md) and the eleven-point stage in
   [ELEVEN.md](ELEVEN.md) restrict the member sizes to at most ten.
   The intersecting-pair case of [LEAVES.md](overlap/LEAVES.md),
   including [INTERVAL.md](INTERVAL.md), rules out two pair members.
   Pair members must intersect each other, so the disjoint case is
   unnecessary for this application.
2. [PROFILES.md](PROFILES.md) gives the signed identity. The
   configuration tests in [KERNEL16.md](KERNEL16.md), the **outer**
   ten-term starts in ELEVEN.md, and [SPARSE16.md](SPARSE16.md)
   suffice for the four-trace estimate. The centred ten-term result
   and the adjacent-pair estimates are unnecessary for the exact value.
3. The unrestricted 125 search below uses those necessary conditions
   and minimality. The 126 run is recorded as a separate intermediate
   result. Neither run assumes the conclusion of the other.

## Choosing a minimal family

Work at target $m=125$ or $126$. Pass first to a family of exactly
$m$ members, keeping any prescribed member. The [star bound](STAR.md)
makes a common point impossible. Use [the size-eleven exclusion](ELEVEN.md)
and [the pair bound](overlap/LEAVES.md) as in PROFILE_REFINEMENT.md.
The profile $P$ consists of **all** covered seven-term APs.
Choose a family of this size with the smallest possible sum of member
sizes, subject only to the prescribed member when present. Its profile
is determined **after** minimizing. Reflection preserves minimality
and preserves the prescribed member used below.

For every covered seven-term AP and either of its six-term endpoint
trims $U$, and also for $U$ equal to the full AP, impose this rule.

* Either $U$ itself belongs to the family or some member misses $U$.

Indeed take an owner $A\supseteq U$. If $U$ meets every member and is
absent, replace $A$ by $U$. Its intersection with each other member
$S$ is the nonempty intersection of the two APs $U$ and $A\cap S$,
hence is an AP. This contradicts minimality. With a prescribed member
we skip the rule whenever $U$ is contained in that member, so we never
require replacing it. This argument need not preserve an arbitrary
fixed profile. It suffices that a globally minimal counterexample, if
one exists, occurs somewhere in the search.

### Scope of the Lean check

[Minimum.lean](minimality/Minimum.lean) checks two steps in the
namespace **Erdos272.Minimality.IsArithInterSet**. The first,
**exists_minimum_size_sum**, produces a minimizing family at the
given cardinality and preserves an arbitrary prescribed subfamily.
The second, **mem_of_minimum_size_sum**, proves the replacement
argument above under the explicit hypothesis that the proposed subset
meets every other member in a nonempty AP. The observation about the
intersection of two APs supplies that hypothesis in the written proof.
The rank estimates and exhaustive search remain external to Lean.

From this directory, with the pinned Lake dependencies prepared, run

~~~sh
python3 -OB minimality/check_minimum.py
~~~

The script checks the extracted predicate against the pinned source,
compiles the standalone module and runs [an importing
audit](minimality/AuditMinimum.lean). Lean 4.33.1 reported only
**propext**, **Classical.choice** and **Quot.sound** for the predicate
and both lemmas. This is a separate check outside the default build.

## Rank and traces

Call a covered $Q$ good if its required traces all occur, each as the
exact intersection with a member. Two definitions are used.

* The basic mode uses [KERNEL16.md](KERNEL16.md). Require both six-term
  endpoint trims, and for consecutive $Q$ also the alternate four points.
* The four-trace mode uses [SPARSE16.md](SPARSE16.md). In the coordinates
  $0,\ldots,6$ along **each** $Q$, require both endpoint trims,
  $\{0,2,4,6\}$ and $\{0,3,6\}$.

In either mode the corresponding rank bound is $m\le1+b+g$, with $b$
the number of covered pairs and $g$ the number of good progressions.
Thus $g\ge m-121$ and the number of failures is at most
$h=|P|-(m-121)$. For $h=0$ every pair must be covered too. The verifier
may check just a subset of those pair requirements. Every listed
progression still needs an owner whether good or not.

The optional [split verifier](split16.cpp) enumerates every
$(m-121)$-element subset of a specified profile, demanding all four
traces on those progressions alone. Any qualifying family has at least
one such choice. No assumption is made about missing traces of the
others, or coverage of every pair when the original $h>0$.

## Checking a branch

The [profile verifier](profiles16.cpp) uses the mask catalogue, graph,
omission bounds and greedy independent classes of [the previous
calculation](PROFILE_REFINEMENT.md). The following refinements preserve
all completions satisfying the conditions above.

1. For an unmet mandatory test let $W$ be its witnesses among remaining
   vertices. An empty $W$ rejects the branch. Otherwise every vertex in
   a completing clique belongs to $W$ or has a neighbor there. Intersect
   the candidates with this union of closed neighborhoods for tests
   with at most 64 choices. Omitting an expensive test of support only
   weakens the pruning. The search can branch on an unmet requirement
   or on vertices left by the greedy colouring, since a completion must
   meet either branching set.
2. With $h>0$, any progression lacking an available witness to an
   unmet trace already counts as a failure. Count each progression once.
   For $h\le4$ also form a possible support $V_Q$ for each progression
   with an unmet trace having at most 48 witnesses. Intersect the
   corresponding closed-neighborhood unions. In a completion making
   $Q$ good, **every** future vertex must be in $V_Q$. Discard vertices
   outside more than $h$ such supports. The bitset for at least $j$
   failures gains each vertex already failing at least $j-1$ that is
   outside the new support. Update in descending $j$.
3. In four-trace mode choose any $h+1$ distinct such progressions if
   available. For each choose one pending trace with witness set $W_Q$.
   At least one of these progressions is good, so the union of
   $W_Q\cap V_Q$ over the choices is a mandatory branching set.
   Taking the smallest lists is only a heuristic.

A surviving clique stops verification even if a final witness is
missing. This conservative check cannot cause a false exclusion.
Bitset overflow or incomplete job counts are errors. All reported exclusions are for minimal families, which
suffices by the preceding argument. No completion is inferred from
reaching a timeout.

### Graph construction

The adjacency predicate on distinct masks is the same as before.
For ordering only, let $f$ indicate a nonempty AP of size at most
nine and let $g$ be its subset Möbius transform. For the candidate
list $L$ the initial degree before the pair restriction is
$$
 \sum_{T\subseteq A} g(T)\,|\{B\in L:T\subseteq B\}|-f(A)
 = \sum_{B\in L\setminus\{A\}} f(A\cap B).
$$
The equality follows by summing $g$ over subsets of each intersection.
The transforms may be computed modulo $2^{32}$ because the final
degree is less than $2^{14}$. The packed unsigned ordering key uses
14 bits for the degree, 4 for $11-|A|$ and 14 for the initial index.
Tie-breaking agrees with increasing mask order. The order never
decides whether two sets are compatible.

## Excluding 125

There are fourteen seven-term APs, ten intervals and four of step
two. Index them in increasing order of their sixteen-bit masks. The
reflection $x\mapsto15-x$ on zero-based points exchanges seven pairs
of progressions. Of $2^{14}$ profiles, $2^7$ are fixed. Counting one
representative per orbit gives 8,256 cases. Those with at most three
progressions cannot reach 125 by the four-trace bound. The remaining
8,017 are exhausted as follows.

| Calculation | Profiles | Search nodes | Largest list |
| --- | ---: | ---: | ---: |
| Direct four-trace search | 8,005 | 21,610,249 | 10,040 |
| Split into 606 selections | 12 | 1,356,533 | 8,027 |
| Total | 8,017 | 22,966,782 | 10,040 |

The twelve split profile masks are
$31,62,63,188,190,191,700,702,703,2750,2751,10943$.
For each we check every choice of four good progressions. These
choices may overlap, but cover every counterexample. The other
profiles use the failure budget directly. Each job ended in an
exclusion. The Python checker enumerates the masks independently
and requires every direct record or every selection in its place.
This excludes a minimal family of size 125 and thus any family of
that size.

The original 23-thread sweep and parallel splits were combined by
taking exactly the partition above. Unfinished direct attempts were
discarded. The split runs used 9 to 12 threads. The complete partition
is specified in [replay16.cpp](replay16.cpp). It checks all 65,536
AP flags and every associated profile restriction against direct
gap comparisons before searching. An earlier unpartitioned pilot
selected four or five good progressions while allowing arbitrary
additional covered progressions. This left large overlapping search
trees. The completed calculation uses the exact covered profile instead.

### Reproduce the exact result

From this directory first run the following prerequisites. Use
Python 3.10+ and a C++20 compiler. The timings and counts refer to
MinGW GCC 16.2.0 on Windows x86-64. The searches are deterministic,
with no node limits. Check command success before continuing and
compare with the tables in the linked notes.

~~~sh
python3 -OB audit_profiles.py
python3 -OB profile_rank.py
python3 -OB kernel16.py
g++ -std=c++20 -O3 -Wall -Wextra -pedantic -D_GLIBCXX_ASSERTIONS overlap/leaves.cpp -o leaves
./leaves
g++ -std=c++20 -O3 -march=native -Wall -Wextra -pedantic large16check.cpp -o large16check
./large16check
./large16check --eleven
./large16check --kernel
./large16check --outer
python3 -OB sparse16.py
g++ -std=c++20 -O3 -march=native -pthread -Wall -Wextra -pedantic sparse16.cpp -o sparse16
./sparse16
~~~

For the main search and coverage check run

~~~sh
g++ -std=c++20 -O3 -march=native -pthread -Wall -Wextra -pedantic replay16.cpp -o replay16
./replay16 125 24 > exact.log
python3 -OB audit_traces.py --mode four --reference 125 exact.log
~~~

The last argument to the executable is the thread count, from 1 to 32.
Require successful exit and the line **All 8017 profiles excluded**.
The audit requires the exact recorded counts in addition to checking
coverage when the reference flag is supplied. The reference digest is
SHA-256 of the sorted distinct direct and split record lines, each
terminated by one LF. It compares reruns of this particular calculation.
It cannot validate the underlying mathematical argument or replace
review of the verifier.

The complete replay on 24 threads took 201 seconds after compilation.
All 8,611 records, including node counts, matched the selected original
runs. This repeats the same clique engine. The separate Python check
of the profile list does not reimplement that search. The earlier
132 control reproduced 3,825,471 nodes. As a rank control, a separate
calculation with a gap-based AP catalogue also found no surviving
kernel support in any of the 121 pair cases modulo 1009.

## Ten-term AP at the centre

The remaining interval after starts 0, 1 and 2 and their reflections
in [ELEVEN.md](ELEVEN.md) is $A=\{3,\ldots,12\}$ in zero-based
coordinates. Keep $A$ as an initial member and restrict candidates to
other rows meeting it in a nonempty AP. Its four seven-term windows
must be in $P$. The ten optional progressions comprise five reflected
pairs. Thus $(2^{10}+2^5)/2=528$ profiles suffice. This uses the basic
mode only. No step depends on the later exclusion of $A$.

The search excluded all 528 profiles in 1,325,640 nodes, with at most
6,405 candidates. A second run reproduced the same individual counts.
Together with the other starts this excludes a ten-term AP **member**
at size 125 or larger. It allows arbitrary non-AP ten-element members.

## Earlier unrestricted exclusion of 126

Of the 8,256 reflection classes, 750 fail $|P|\ge5$. For the remaining
7,506 use the basic mode except for the three six-window profiles
with masks 63, 190 and 700. For each of these use the split verifier
on all six choices of five good progressions. The mask indices are
zero-based among the surviving profiles ordered by increasing mask.

| Calculation | Profiles | Search nodes |
| --- | ---: | ---: |
| Basic mode | 7,503 | 41,553,849 |
| Four-trace splits | 3 (18 selections) | 42,584 |
| Total | 7,506 | 41,596,433 |

The largest list had 8,027 vertices. The initial 22-thread basic
run was interrupted after about ten minutes with just indices 6, 49
and 355 pending. Only completed records were used. The split calculation
on 18 threads closed those cases in about two seconds after compilation.
The direct unpartitioned search for the centred interval was also
stopped and is unnecessary. These elapsed times are specific to the
Windows x86-64 runs with MinGW GCC 16.2.0. There are no random seeds.

## Replaying the intermediate runs

First reproduce the prerequisites of PROFILE_REFINEMENT.md, including
KERNEL16.md, the size-eleven stage and the first three ten-term starts.
For the four-trace mode reproduce SPARSE16.md as well. In this directory
run the following commands. Each numerical range includes its start
and excludes its stop. Omitting both runs the full list.

~~~sh
g++ -std=c++20 -O3 -march=native -pthread -Wall -Wextra -pedantic profiles16.cpp -o profiles16
g++ -std=c++20 -O3 -march=native -pthread -Wall -Wextra -pedantic split16.cpp -o split16
./profiles16 --centre 125 4 > centre.log
python3 -OB audit_traces.py --mode centre 125 centre.log
./profiles16 --traces 126 22 0 6 > part1.log
./profiles16 --traces 126 22 7 49 > part2.log
./profiles16 --traces 126 22 50 355 > part3.log
./profiles16 --traces 126 22 356 7506 > part4.log
./split16 126 18 63 190 700 > split.log
python3 -OB audit_traces.py 126 part1.log part2.log part3.log part4.log split.log
~~~

[The Python audit](audit_traces.py) generates seven-term progressions
independently from sorted combinations, reconstructs the profile list
and checks every index and mask, including all selections of each split.
A job writes its record only after returning without an unresolved
clique. Preserve the logs if interrupted and rerun any missing ranges
to separate files. The audit requires all indices and rejects conflicting
duplicates. It checks coverage, not the internal clique search. Logs
must come from the stated verifier. This is a computer-assisted proof
for review. No Lean verification is claimed.
