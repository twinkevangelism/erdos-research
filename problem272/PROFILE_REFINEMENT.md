# Unrestricted bounds at order 16

**Computer-assisted result for review.** On $[16]$, for distinct
subsets whose pairwise intersections between different members are
nonempty arithmetic progressions (APs), including one or two terms,
the maximum satisfies

$$
t(16)=124 .
$$

The [trace search](TRACE_SEARCH.md) excludes 125. The earlier profile
runs documented below, on their own, give
$$
124\le t(16)\le 126 .
$$

The earlier runs alone do not decide attainability of 125. We make no priority
claim. The argument builds on the seven-term profiles and signed
rank of [Cameron-Lyons](https://github.com/Cameron-Lyons/formal-math-lab/blob/38106d72c9812c4edcfb8de714539c71d40d2506/erdos/272-ap-intersections/sixteen/notes/signed-rank.md),
and the [fixed-centre bound](STAR.md).

## Checking the lower bound

Use the [Szabó construction](SOURCES.md) with centre 8. Start with
all sets through 8 of size at most three. For each $d=1,2,3$, in
$Q_d=8+d\{-2,-1,0,1,2\}$ delete the two non-AP triples through 8.
Add $Q_d$ and its two four-term endpoint trims. This gives
$121-6+9=124$ distinct members. [audit_profiles.py](audit_profiles.py)
checks all 7,626 intersections by sorting and comparing successive gaps.
The construction has a common point.

## Coupling two structural restrictions to the profile search

Suppose a family of the target size $m$ exists, taking a subfamily
of exactly that size first if needed. Here $125\le m\le131$.
The [fixed-centre bound](STAR.md) forces empty total intersection.
Use the following two restrictions.

1. By [the large-member search](LARGE16.md) and its
   [eleven-point stage](ELEVEN.md), all members have size at most ten.
2. By [the transversal bound](overlap/LEAVES.md) there is at most
   one two-element member. In particular any two pair candidates can
   be declared incompatible. No additional consequence about near
   transversals is used.

The [profile proof](PROFILES.md) applies with $m$ replacing 132.
Let $P$ list **all** seven-term APs contained in members, and let
$\ell$ count the nine- and ten-term AP members. The rank inequality is
$$
m\le121+|P|+\ell.
$$
This inequality uses the sizes and intersection restrictions there,
independently of the numerical target. Let $b(P)$ count all nine-
and ten-term APs whose seven-term subprogressions belong to $P$. If
$121+|P|+b(P)<m$ the profile is impossible. Otherwise at least
$m-121-|P|$ long AP members are needed, and every listed seven-term
AP needs an owner.

The [verifier](profiles16.cpp) enumerates every profile up to reflection
and applies exactly the clique search of PROFILES.md with the two
restrictions above. With $q$ selected omissions of $p$ and common
intersection $I$ of those omissions as in LARGE16.md, at most
$\min(1,|I|)$ final pair members can contain $p$. Hence the remaining
number of required omissions is at least
$$
\max\!\left(1,m-105-\lfloor\min(p-1,16-p)/2\rfloor-\min(1,|I|)\right)-q.
$$
All branch bounds thus apply to every feasible completion. The
default target 132 keeps the earlier, weaker restrictions and reproduces
the original search. With multiple threads each job is one complete
profile. The masks, AP catalogue, target and exclusion rules are fixed
before the workers start. Each worker has its own search state. Every
job must finish successfully and the completed count must equal the
number of jobs. A capacity failure or unresolved branch is an error.

## Further reduction for targets 125 to 127

These runs additionally require [the kernel check](KERNEL16.md),
including its eight configuration searches. It shows that the rank test
can drop the long-AP allowance even if some such members occur.
Consequently the program skips profiles with $|P|<m-121$.

At $|P|=m-121$, every pair must be covered, and both endpoint trims
of every seven-term AP in the profile must occur as exact traces.
These requirements are proved in KERNEL16.md. For speed the search
uses only the 16 requirements with the fewest candidate witnesses,
breaking ties by their index in the generated list. Each requirement
is checked against the selected rows. If still unsatisfied, some
remaining candidate must witness it. An empty list rejects the node,
and a short list supplies another exhaustive branching set. These are
additional necessary conditions. Ignoring the other requirements
cannot discard a solution. The branch that tests a minimum number of
long APs is inactive at these targets because $m-121-|P|\le0$.

## Execution and controls

The order of testing was 132, then 130 and lower targets as feasible.
The initial 130 test on the six canonical profiles consisting of nine
or ten interval windows was only a pilot. The table gives full runs
of the published code, with no search time limit or node cutoff.
There is no random seed. The final 127 run exceeded the initial
ten-minute estimate. Timings are wall seconds on Windows x86-64,
MinGW GCC 16.2.0.

| Target excluded | Rank exclusions | Graph searches | Nodes | Largest candidate list | Threads | Seconds |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 132 | 6,374 | 1,882 | 3,825,471 | 6,521 | 6 | 47 |
| 130 | 4,997 | 3,259 | 10,130,213 | 8,027 | 12 | 71 |
| 129 | 3,947 | 4,309 | 24,405,341 | 8,027 | 12 | 178 |
| 128 | 2,733 | 5,523 | 63,690,896 | 10,040 | 12 | 378 |
| 127 | 1,751 | 6,505 | 121,167,821 | 6,467 | 20 | 698 |

Each row totals 8,256 reflection classes. The 132 run reproduced the
single-threaded result in PROFILES.md. The separate Python audit tests
all subsets of the indicated lengths by direct gap comparison, enumerates
profiles by tuples and verifies the reflection counts independently of
the C++ mask ordering. The numbers of searches by profile size from 5
through 14 at 130 were 3, 133, 338, 1,034, 1,001, 511, 182, 49, 7 and 1.

Reproduce the prerequisite checks in [LARGE16.md](LARGE16.md),
[ELEVEN.md](ELEVEN.md) and [LEAVES.md](overlap/LEAVES.md), including
their dependencies. For 127 also reproduce [KERNEL16.md](KERNEL16.md).
With large16check compiled as in ELEVEN.md, run in this directory

~~~sh
python3 -OB audit_profiles.py
python3 -OB profile_rank.py
python3 -OB kernel16.py
./large16check --kernel
g++ -std=c++20 -O3 -march=native -pthread -Wall -Wextra -pedantic profiles16.cpp -o profiles16
./profiles16 132 6
./profiles16 130 12
./profiles16 129 12
./profiles16 128 12
./profiles16 127 20
~~~

The last argument is the number of threads. Reducing it changes the
time and job scheduling, with the same search tree for each profile.
Merely supplying a smaller target does not certify anything unless
all corresponding checks finish. The Python and C++ results are
computational evidence supporting a computer-assisted proof, with
no Lean verification claimed.
