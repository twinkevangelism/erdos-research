# WOWII 199 at order 14

**Current resume points are in [CURRENT.md](../CURRENT.md).** The notes below
preserve the December 13 computations and their earlier checkpoints.

**Computational progress for review.** No counterexample was found in
the complete order-14 cases of connectivity one, two and five. The
connectivity-three and connectivity-four cases remain open here.
The [order-13 exclusion](ORDER13.md) and its written coverage reduction
are the starting point. This work has no Lean certificate or priority
claim, and does not address the corresponding order for WOWII 189.

| Connectivity | Initial matrix profiles | Result |
| ---: | ---: | --- |
| 1 | 2,087 | Complete, zero candidates |
| 2 | 73,551 | Complete in adjacent ranges, zero candidates |
| 3 | 929,244 | Incomplete |
| 4 | 718,573 | Incomplete |
| 5 | 873 | Complete, zero candidates |
| At least 6 | Not searched | Excluded by the written boundary argument |

The initial counts come from independent [Burnside enumeration](burnside.py).
These are matrix orbits before graph completion, not graph isomorphism
counts. At connectivity two the successful runs cover [0,69000) and
[69000,73551), in about 59 and 90 seconds. All completed records are in
[evidence/](evidence/). The one-worker connectivity-five run took about
2.7 seconds and connectivity one took about 17.6 seconds. The source
was compiled with GCC 14.2.0 and C++20, using
`-O3 -Wall -Wextra -Wpedantic -Werror`, with no random seed.

## General written exclusions

[BOUNDARY.md](BOUNDARY.md) now contains two additional arguments.

* For every connectivity $k\ge5$, a counterexample needs at least
  $2k+5$ vertices. The proof uses the independent-set reduction,
  a hole count and elementary bipartite closure. It explains the
  order-14 connectivity-five result without enumeration.
* Connectivity one cannot give a counterexample at any order. An
  induced-tree bound of three forbids a claw and an induced four-vertex
  path. A connected graph with neither has independence number at
  most two, forcing a spanning path by the earlier independent-set lemma.

These are written proofs awaiting independent human review or formalization.

## What made the search faster

The [plan](PLAN14.md) records the successive hypotheses and budgets.
All new search options are disabled by default.

* `--guided-paths` spends the existing bounded path budget on vertices
  with fewer remaining neighbors and forced endpoint restrictions.
  Only finding an actual path removes a graph branch. Failure or
  exhaustion of the budget never excludes the graph.
* `--prefix-connectivity` uses the final cut requirement early. If
  $t<k$ row vertices remain unintroduced, delete all of them and another
  $k-1-t$ prefix vertices. The surviving graph is already fixed and
  must be connected. Otherwise no completion can have connectivity $k$.
  This completed the connectivity-two case after its original pilot
  timed out.
* `--possible-connectivity` builds the graph containing every allowed
  edge. A row pair with more than $k$ exclusive column neighbors cannot
  be adjacent, since those neighbors and the pair would induce a tree
  of at least $k+3$ vertices. Every actual completion is a spanning
  subgraph of this upper graph. If the upper graph has minimum degree
  below $k$, or a cut of $k-1$ vertices, reject the entire profile.

For example, connectivity-three profile 1180 has row masks
`30 30 30 30 29 29 27 27 0` on five independent columns. The zero
row cannot be adjacent to any other row: that row's four column
neighbors plus the zero row would be independent leaves of a forbidden
six-vertex star. It is therefore isolated. The old search noticed this
only while assigning the last row. The check on the graph of allowed edges rejects
the profile before choosing any row edges.

Two exploratory variants checked exact paths on individual row-edge
types. Neither improved the exclusion counters on the 2,000-profile
benchmark, and both added runtime. Those variants were not retained.

## Replay and validation

From the repository root run

```bash
python3 -BOO counterexamples/verify_order14.py
```

The command repeats the previous default controls, independently tests
the new restrictions, and replays the archived completed cases and the
explicit connectivity-four prefix. Each subprocess is capped at five
minutes. For individual records use `--case`; use `--controls-only`
to omit the order-14 replays. The verifier checks range boundaries
against the independent matrix counts and prints which cases are
complete. It does not turn the timeout records into complete cases.

The finite controls include 202,012 fixed-start path decisions on
33,866 labelled graphs, 1,004,340 graph/connectivity/prefix checks,
and 74,568 small incidence matrices. These use separate endpoint DP
or direct vertex-cut checks. All new options together also passed
the small-order search controls through 12, and profile 1180 was
rejected with zero graph branches. Default archived outputs were
preserved. The general coverage argument and the C++ implementation
remain proof dependencies.

## Unfinished pilots

The later [cache experiment](PATH_CACHE.md) advances connectivity four
to 67000. Connectivity three still resumes at 60025.

The original five-minute runs timed out at connectivity three and four.
The check on the graph of allowed edges reached much further within the same
cap, but also timed out. Both latest runs exited 124 without a candidate.

| Connectivity | Completed prefix confirmed by last heartbeat | Full domain | First unresolved profile |
| ---: | --- | --- | ---: |
| 3 | [0,60025) | [0,929244) | 60025 |
| 4 | [0,66857) | [0,718573) | 66857 |

The latest [connectivity-three heartbeat](evidence/n14-k3-latest-timeout.progress)
and [connectivity-four heartbeat](evidence/n14-k4-latest-timeout.progress)
are conservative checkpoints. A started profile is not complete.
The final five seconds may contain extra work that these records do
not certify. Older heartbeat records are retained for comparison;
their ranges overlap the new ones and must not be added to them.

To resume one case, build the source and use the next unresolved
ordinal. For example, from the repository root run

```bash
mkdir -p counterexamples/runs
g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic -Werror \
  counterexamples/independent.cpp -o counterexamples/runs/independent
timeout 300 counterexamples/runs/independent 14 3 \
  --row-symmetry --all-path-starts --guided-paths \
  --prefix-connectivity --possible-connectivity \
  --profile-range 60025 929244 --progress-seconds=5 \
  >counterexamples/runs/resume14-k3.log \
  2>counterexamples/runs/resume14-k3.progress
```

For connectivity four use `14 4` and change the range to `66857 718573`. A timeout requires another
explicit partial record. Keep the canonical profile ordering stable
when combining ranges.

The initial next step was to retain the row-edge sets
used by successful spanning paths. Any completion containing such a
set is already traceable. Reusing those certificates across branches
may remove work that the current bounded shortcut repeats. Validate
any such learning against small graphs before scaling. The [cache experiment](PATH_CACHE.md) now implements
this option. A feasible
relaxation without a spanning path still needs the full definition-level
counterexample checks.


## Later path-cache checkpoint

The [bounded cache experiment](PATH_CACHE.md) completed [66000,67000)
in both modes without a candidate. Together with the previous heartbeat
this confirms [0,67000). **Connectivity four now resumes at 67000.**
The table and command above preserve the older five-minute pilot.
Use 67000 in its place for a fresh run.
