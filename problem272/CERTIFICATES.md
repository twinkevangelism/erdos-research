# Certificates for empty total intersection

These exclude 80 members on 13 points and 93 members on 14 points, with
no upper limit on the length of pairwise intersections. The two proof
streams are independent of Yang's theorem. [SHORT.md](SHORT.md) gives
the required rank argument. This is a computer-assisted proof with an
external C++20 verifier. The finite computation is outside Lean.

## From the rank bound to a disjoint list of roots

Write $k=\binom n2+2$. Suppose a valid family has empty total intersection
and size at least $k$. No member can be empty, and a singleton would be a
common point. Pair members are retained. The rank bound implies that some
member contains a seven-term AP. Call any such subset an **anchor**.
The anchor itself need not be an AP.

There is a subtlety in reducing to exactly $k$ members. An arbitrary
subfamily can acquire a common point. Retain the anchor and for each
$i\in[n]$ choose one member omitting $i$. This uses at most $n+1\le k$
members. Pad with arbitrary further members to reach $k$. This preserves
empty intersection, the anchor and every required pair condition.

Order the masks of size at least two by listing all anchors first, in
decreasing cardinality with ties broken by increasing integer mask. Then
list the other masks in increasing order. An anchor containing several
seven-term APs is listed once. Every target has a unique least mask in
this order. The zero-based rank of that mask specifies its root. Only
later neighbors can occur with it. For this comparison every non-anchor
can use the same sentinel rank after all anchors.

At 13 use every root. At 14 let $R$ be reflection $i\mapsto n+1-i$.
Reflection reverses a progression with the same gaps, commutes with
intersection and preserves anchors and the nonstarred condition. For
each family choose an orientation whose least rank $r$ is no larger
than the least rank of its reflection. Skip an anchor whose reflection
has rank less than $r$. Each candidate $v$ must have rank **greater**
than $r$ and reflected rank **at least** $r$. Equality is possible if
$v$ is the reflected anchor. In a tie both orientations may survive.
The root partition is disjoint for oriented families, without any need
to count reflection orbits of families. No other permutation is used.

| Order | Seven-term APs | Anchors | Tested | Reflected | Inclusive ranks |
| ---: | ---: | ---: | ---: | ---: | :--- |
| 13 | 8 | 300 | 300 | 0 | 0–299 |
| 14 | 10 | 752 | 380 | 372 | 0–751 |

## What the proof stream means

Decompress each gzip file. At every tested root, in order, read a list
of little-endian unsigned 16-bit masks. The length is determined by the
exact candidate set just described. The verifier checks a permutation of
that entire set. Its order supplies local indices starting at zero. Then
read one byte per search node in preorder, beginning at the root. A
reflected root contributes no bytes. The verifier requires EOF after
the last tree. The stream cannot supply its own target, ranks or bounds.

A node has a selected clique, its intersection $C$, a pool $P$ of
remaining candidates compatible with every selection, and a deficit $d$.
Initially the clique consists of the anchor and $d=k-1$. A certificate
proves that no $d$-clique in $P$ completes the selection with empty
intersection. The following tags are exhaustive.

| Tag | Check |
| --- | --- |
| 0 | The pool has fewer than $d$ candidates. |
| 1 | At most $d-1$ greedy independent classes cover $P$. |
| 2 | Take the nonempty set of uncolored vertices after $d-1$ classes and branch on it. |
| 3 | For $d>0$, some point in $C$ lies in every candidate. For $d=0$, require $C\ne\varnothing$. |
| $4+p$ | Point $p+1$ belongs to $C$, with $0\le p<n$. Branch on the nonempty set of all candidates omitting it. |

At $d=0$ only tag 3 can succeed. An actual nonstarred target has no
valid terminal proof. Unknown tags, premature EOF, extra bytes, repeated
or invalid header masks, empty splits and false leaf conditions all fail.

For a greedy class start with all uncolored vertices. Take the smallest
eligible index, remove it from the uncolored vertices, and remove it and
all its neighbors from eligibility for this class. Continue until no choice
remains. Each class is independent, by induction on its construction. A
clique uses at most one vertex per class. This proves tag 1 and forces
any completing clique to meet the leftover set for tag 2. At a point
branch such a clique must meet the specified set of avoiders to remove
that point from the intersection.

In either branch let $B$ be the forced set. Visit every $v\in B$ in
**decreasing local index**. Remove $v$ from the current pool, then
recurse with the remaining pool intersected with its neighbors, deficit
$d-1$ and common set $C\cap v$. Previously tried members of $B$ stay
removed at the parent. Vertices outside $B$ remain available, including
colored candidates. Every completing clique has a unique largest-index
member of $B$ and belongs to that child. This proves the branch step by
induction on $d$. Together with the root partition and rank argument it
proves the two exclusions.

Minimum-degree removal is used only to order vertices. Removing a vertex
of minimum remaining degree updates remaining degrees by subtracting one
on each incident edge. In particular the forward degree of a root bounds
the number that can be added there. A candidate with fewer than $d-1$
neighbors in a pool could never occur in a $d$-clique. The certificate
requires the entire initial pool and does not rely on any implicit degree
deletion. Its verifier accepts any permutation.

## Audit and reproduction

Run from the repository root, using GNU Bash, GNU coreutils, gzip, GNU
xargs, GCC 14.2.0 and Python 3.12.16 with the standard library. The
worker processes are single-threaded and deterministic. No random seed is
used. Measured on an AMD EPYC 9V74 with other jobs sharing the host.

```sh
mkdir -p runs .scratch
time JOBS=4 bash problem272/verify.sh > runs/verify272.log 2>&1
time JOBS=4 bash problem272/regenerate.sh > runs/generate272.log 2>&1
```

The first command performs all witness checks, tests and certificate
replays. The second regenerates the proof streams and compares raw bytes
with the archive. Both default to one worker. Set LIMIT to a CPU limit
in seconds per generation job if desired. A timeout is a failure, even
if the associated file is present. The separate unrestricted search is
documented in [SEARCH.md](SEARCH.md).

To replay only the two exclusion streams without Python or the ledgers,
use the following direct commands together with the rank argument and
its short finite check. Each C++ invocation covers **all** raw root ranks.

```sh
mkdir -p .scratch
python3 -OB problem272/check_short.py
g++ -std=c++20 -O3 -march=native -Wall -Wextra -pedantic -DNDEBUG problem272/replay.cpp -o .scratch/replay
gzip -dc problem272/evidence/13.bin.gz > .scratch/13.bin
gzip -dc problem272/evidence/14.bin.gz > .scratch/14.bin
.scratch/replay --nonstar .scratch/13.bin
.scratch/replay --order14 --nonstar .scratch/14.bin
```

The flag `--nonstar` is essential. The older default mode only addresses
a different order-13 pilot with no pairs. Optional final arguments
`FIRST LAST` require a file containing exactly that inclusive interval.

The independent verifier [replay.cpp](replay.cpp) reconstructs the AP
predicate from successive point positions and builds the induced graph
itself. It shares no solver source. [audit_certificates.py](audit_certificates.py)
independently generates progressions by start and step, checks both
ledgers, masks, header permutations, tags and hashes, then invokes that
verifier on contiguous slices. Order 14 is split into 0–583, 584–681,
682–689, 690–699, 700–741, 742, 743 and 744–751. The slices concatenate
byte for byte to the raw proof. Their lengths, hashes, times and counters
are in [replay.log](evidence/replay.log). The C++ recursion determines
how many nodes to read without relying on the ledger. The two checks
together prevent accepting an empty or truncated range.

| Order | Count leaves | Color leaves | Common leaves | Color splits | Point splits | Nodes | Raw bytes |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 13 | 0 | 873438 | 6264 | 163372 | 0 | 1043074 | 1642150 |
| 14 | 0 | 13142634 | 324752 | 6956136 | 8144 | 20431666 | 21645064 |

[13.tsv](evidence/13.tsv) and [14.tsv](evidence/14.tsv) assign every
root one status, permutation strategy and node count. The raw hashes in
[generation.log](evidence/generation.log) use generation intervals, which
differ from the independent replay intervals. [test_replay.py](test_replay.py)
also encodes small trees by plain list operations. Its mutations include
invalid headers, wrong order, a boundary reflection error, missing children,
a false common-point claim, an invalid point branch and trailing bytes.
[test_checker.py](test_checker.py) exercises malformed witnesses. Tests
use Python `-OB` and the verifier is built with `-DNDEBUG`.

## Generation and unsuccessful attempts

Compile [core.cpp](core.cpp) with `-DORDER=13` or `-DORDER=14` and
`-std=c++20 -O3 -march=native -Wall -Wextra -pedantic`. The invocation
is `coreN FIRST LAST CPU_SECONDS OUTPUT MODE` with inclusive bounds.
Exit 0 means the requested range completed, 1 indicates an error, 2 a
timeout, and 3 a witness. Zero CPU seconds disables the timeout. The
deadline is checked at roots and every 4096 calls.

Global minimum-degree removal breaks ties by largest size and lowest
mask. Local minimum-degree removal within a root uses the resulting
reverse global order as a tie breaker. Color in reverse local removal
order. In `plain` mode use color splits. In `avoid` allow a point split
if the smallest available avoiding pool has at most 100 members, breaking
ties by smallest point. The `reverse` mode also reverses the local tie
breaker. The threshold is solely a speed heuristic. Each choice is checked
by the same proof rules.

The table records the completed jobs used to form the archive, including
fresh runs of the two extracted prefixes. Times are per worker, in seconds.
The original runs used equivalent mode-specific binaries, later consolidated
into [core.cpp](core.cpp). The script records all bounds for regeneration.

| Order | Ranks | Mode | CPU limit | CPU | Wall |
| ---: | :--- | :--- | ---: | ---: | ---: |
| 13 | 0–299 | plain | 300 | 31.05 | 37.36 |
| 14 | 0–583 | plain | 0 | 51.45 | 58.11 |
| 14 | 584 | reverse | 50 | 1.76 | 3.92 |
| 14 | 585–600 | avoid | 0 | 2.54 | 3.19 |
| 14 | 601–678 | reverse | 400 | 5.76 | 16.16 |
| 14 | 679–681 | avoid | 120 | 30.20 | 56.11 |
| 14 | 682–699 | reverse | 400 | 163.92 | 262.37 |
| 14 | 700–741 | reverse | 400 | 40.68 | 102.58 |
| 14 | 742 | reverse | 720 | 88.99 | 125.91 |
| 14 | 743 | plain | 450 | 284.37 | 464.32 |
| 14 | 744 | plain | 450 | 199.18 | 370.49 |
| 14 | 745–747 | plain | 450 | 118.15 | 221.02 |
| 14 | 748–751 | plain | 450 | 100.15 | 183.77 |

The initial order-13 pilot required sizes at least three. With a 55 s
CPU limit it finished 0–260, interrupted 261 and left 262–299 untested.
Three 25 s trials on 250–299 left 252–299 and 293–299 unfinished in
the first two variants. Local reordering and descending branching then
finished this narrower problem in 21.67 CPU seconds on 0–299. Pair
members were restored for the archived result.

At 14 the plain run on 0–741 (440 s limit) was stopped in 584, leaving
584–741 unfinished. The avoiding run on 585–678 (250 s) stopped in 601,
leaving 601–678 unfinished. Both completed prefixes were regenerated and
compared. Rank 584 hit 120 s in avoid mode. Rank 742 hit 240 s in plain
and 120 s in avoid mode. Reversing the local ties resolved both. Duplicate
avoid trials for 743 and 744 were abandoned, and alternate trials on
686–689 and 690–699 were discarded. No incomplete tree or overlapping
trial supplies any exclusion. The final coverage has no missing ranks.

A clean [regeneration](evidence/regeneration.log) with the final source,
`JOBS=4` and no cutoff took 5 min 49.684 s wall time. Both raw files matched
the archive byte for byte. A [further replay](evidence/second-replay.log)
through the Python ledger checker with four workers took 5 min 32.754 s.
These elapsed times depend on the machine and other concurrent jobs.
The [end-to-end run](evidence/full-replay.log) of `JOBS=4 bash problem272/verify.sh`
then passed in 6 min 6.065 s, including two test suites, witness checks,
small-order enumeration, arithmetic tables, unrestricted audit and a full
replay of both nonstarred certificates.
