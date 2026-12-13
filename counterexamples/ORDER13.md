# WOWII 199 at order 13

**Computational result for review.** Under the
[order-12 coverage reduction](ORDER12.md), no counterexample to WOWII 199
exists at order 13. All five possible connectivities were exhausted.
The initial profile counts agree with independent Burnside enumeration.
Coverage still relies on the written reduction and the C++ implementation.
This is not a Lean verification and does not settle order 13 for WOWII 189.

The connectivity-four and connectivity-five cases came from
[PR 21](https://github.com/twinkevangelism/erdos-research/pull/21).
The remaining cases were completed using the two optional improvements
below. No priority claim is made.

## Connectivity 4: completed computation

The bare cross graph has seven rows and six independent columns.
A spanning path using only cross edges must start and end in rows.
The existing bounded shortcut starts in columns, so it cannot find
such a path at the root of this case. The first profile, for example,
has row masks `62 62 62 61 61 61 59` and admits
`12–5–11–4–10–0–9–3–8–2–7–1–6` (columns 0–5, rows 6–12).

The opt-in exact root test uses subset dynamic programming. For each
subset it computes the set of possible path endpoints, starting from
singletons and extending by one adjacent unused vertex. A positive
result prunes only because a path on the cross edges survives every
completion. A negative result leaves the original extension search
in place. The default invocation still uses the existing shortcut.

Reproduce from the repository root with GCC 14.2.0 or another C++20 compiler:

```bash
mkdir -p counterexamples/runs
g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic -Werror \
  counterexamples/independent.cpp -o counterexamples/runs/independent
counterexamples/runs/independent 12 4 | diff -u counterexamples/evidence/k4.log -
counterexamples/runs/independent 13 4 \
  --exact-root-path --profile-range 0 20517 --progress-seconds=5
```

The order-12 control matched byte-for-byte. Two adjacent order-12
batches reproduced all unsliced counters when summed. The expected
order-13 starting count of 20,517 also follows from the independent
Burnside count in [burnside.py](burnside.py). The native run exited
successfully in 20.884 wall seconds on one worker:

```text
n 13 k 4 profiles 20517 pair_ok 4750 branches 1510433 shortcuts 20000 leaves 1408 connected_at_least_k 192 candidates 0 range_begin 0 range_end 20517
```

## Connectivity 5: both profiles admit a spanning path

Mark seven independent columns, leaving six row vertices. Each column
can miss at most one row by the minimum-degree bound. Each row must
miss at least one column, since a full row induces an eight-vertex
star. Thus the missing-column sets for rows 0–5, up to relabelling,
are `{0},{1},{2},{3},{4},{5}` or `{0,6},{1},{2},{3},{4},{5}`.
With vertices 6–12 denoting columns 0–6, the same cross-edge path
works in both profiles:
`12–1–6–2–7–0–8–3–10–5–9–4–11`.
Adding row edges cannot destroy this path. Connectivity at least 6 is
impossible in the reduction because there are fewer than k rows to
supply each column's required k neighbours.

## Archived connectivity-three pilot

The earlier one-worker `timeout -k 2s 60s` run with
`13 3 --exact-root-path --profile-range 0 156809 --progress-seconds=5`
timed out. The last heartbeat confirmed the zero-based half-open
range `[0,66)` completed and profile 66 in progress, with no
candidate reported. That checkpoint could be resumed with `--profile-range 66 END` where
`66 < END <= 156809`. Keep the same source and options when combining
batches. On timeout, restart at the latest logged `next_profile`;
a started profile is not counted as complete. The 156,809 figure is
an initial pattern count, not a completed search.


## Completing the remaining cases

The [continuation plan](PLAN13_NEXT.md) adds two optional restrictions.
Neither changes the default order-12 outputs.

* **Equivalent rows.** Vertices with identical cross-neighborhoods may
  be permuted. Encode the internal graph as a sequence of lower-triangle
  row masks. A graph that is lexicographically greatest in its full
  equal-row permutation orbit passes every prefix comparison against
  swaps of introduced equal rows. All compared edges are fixed at that
  prefix. Thus a prefix improved by one such swap can be discarded
  without losing every representative of a graph.
* **Row endpoints.** The old bounded path shortcut starts only in the
  independent columns. At $n=13,k=3$ there are eight rows and five
  columns. A spanning path with both endpoints in rows needs only two
  internal row edges, whereas starting in a column needs at least three.
  The new option tests all starts with the same budget of 200 visits
  per start. Only finding a path removes a branch. Failure or budget
  exhaustion leaves the completion search intact.

The symmetry-only pilot completed profiles [0,1148) before being
interrupted after about 85 seconds to use the faster endpoint test.
That pilot is superseded by the complete runs below.

| Connectivity | Initial profiles | After pair test | Final exact path tests | Seconds |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1,345 | 326 | 0 | 3.35 |
| 2 | 29,141 | 3,794 | 59 | 56.71 |
| 3 | 156,809 | 12,720 | 765 | 118.65 |
| 4 | 20,517 | 4,750 | 192 | 20.88 |
| 5 | 2 | 2 | 0 | 0.004 |

There were no candidates. The 1,016 exact path tests all found a
spanning path. Initial matrix profiles, intermediate graph assignments
and isomorphism classes are different counts. These are matrix orbits,
not an enumeration of graph isomorphism classes. Summing the five
independent counts gives **207,814** matrix profiles.

## Verification

From the repository root run

```bash
python3 -BOO counterexamples/verify_order13.py
```

The script rebuilds the C++ programs, repeats the old checks and both
optional controls on orders 6–12, and replays all five order-13 records
from [evidence/](evidence/). A subprocess exceeding five minutes fails.
It also rejects invalid flags and out-of-domain ranges, and verifies
that adjacent ranges reproduce all eight additive counters.

[The symmetry test](test_row_symmetry.cpp) independently enumerates
permutations on all 16,933 internal graph/grouping pairs through five
rows. Every global maximum passes every prefix test. This checks
a finite domain and accompanies the general reasoning above. Each
order-13 profile count is also reproduced by [burnside.py](burnside.py).
The new option outputs were obtained with GCC 14.2.0, C++20,
`-O3 -Wall -Wextra -Wpedantic -Werror`, one thread and no random seed.

The [connectivity bound](BOUNDARY.md) additionally gives a written
exclusion at $n=2k+3$ for all $k\ge2$, explaining the small
connectivity-five case without a search. Its proof still needs
independent human review or formalization.
