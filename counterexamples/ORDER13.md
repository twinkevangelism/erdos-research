# WOWII 199 at order 13: connectivity 4 and 5

**Computational result for review.** Under the
[order-12 coverage reduction](ORDER12.md), there is no order-13
counterexample of connectivity 4 or 5. This does not settle order 13:
connectivities 1 and 2 have not been run here, and connectivity 3 was
only piloted. This is not a Lean verification of coverage.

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

## Connectivity 3: partial pilot, resume at 66

The one-worker `timeout -k 2s 60s` run with
`13 3 --exact-root-path --profile-range 0 156809 --progress-seconds=5`
timed out. The last heartbeat confirmed the zero-based half-open
range `[0,66)` completed and profile 66 in progress, with no
candidate reported. Resume with `--profile-range 66 END` where
`66 < END <= 156809`. Keep the same source and options when combining
batches. On timeout, restart at the latest logged `next_profile`;
a started profile is not counted as complete. The 156,809 figure is
an initial pattern count, not a completed search.
