# Streamed SAT certificates

**512 additional order-14 profiles excluded; no counterexample found.**
The [plan](PLAN_SAT_STREAM.md) first tested the existing 32-profile sample,
then allowed one 60-second pilot for each unresolved connectivity.
Both pilots completed and every saved proof was independently replayed.

| Connectivity | New verified interval | Next unresolved | Witness events | Proof nodes | Seconds |
| ---: | --- | ---: | ---: | ---: | ---: |
| 3 | [91273,91529) | **91529** | 190 | 256 | 9.4350 |
| 4 | [88725,88981) | **88981** | 1,041 | 280 | 7.0737 |

Together with the previous evidence, the computational prefixes are
[0,91529) and [0,88981). Both full cases remain open. The written graph
coverage reduction remains a dependency; this is not a Lean theorem.
No new mathematical obstruction family emerged from these negative runs.
The next search at this checkpoint was WOWII 189; its
[completed family search](BLOWUPS189.md) was followed by
[133 through order 14](C4FREE133.md). Retain these checkpoints for 199
and follow [CURRENT.md](../CURRENT.md).

## What changed

The [range exporter](query_profiles.cpp) uses the existing generator and
query mode to enumerate a requested interval once. Its JSON lines exactly
match the individual queries. The [runner](sat_stream.py) starts one
persistent worker and constructs a fresh SAT solver for each matrix.
It shares no learned clauses across profiles. The original solver,
independent proof checker and archived source files remain unchanged.

Each profile has an eight-second refinement allowance, at most 1,000
iterations, and a parent-enforced 20-second cap including proof generation
and replay. The parent also enforces the range budget while waiting for
the worker. It stops at the first unresolved profile and never skips a gap.
Worker cleanup follows the search deadline. A zero driver exit status
alone does not certify completion: replay the bundle and its ledger.

On the same 32-profile sample, the new workflow took **2.9789 seconds**:
0.5268 at connectivity three and 2.4521 at connectivity four. The initial
SAT workflow took 36.4957 seconds and the recorded C++ search took 5.2304
seconds. This is about a twelvefold improvement over the initial SAT
workflow on this sample, not a general speed guarantee.

## Independent replay

The [bundle checker](check_sat_stream.py) imports only the separate
standard-library graph/Boolean checker. It verifies matrix order, source
hashes, proof identities, every graph witness, all Boolean proof branches
and the exact contiguous frontier. The pilots contain 13,213 clauses,
1,231 witnesses of all three types (tree, cut and spanning path), and
536 proof nodes. Some connectivity-four proofs require branching.

```bash
python3 -BOO counterexamples/check_sat_stream.py counterexamples/evidence/stream-pilot-k3
python3 -BOO counterexamples/check_sat_stream.py counterexamples/evidence/stream-pilot-k4
python3 -BOO counterexamples/test_sat_stream.py
python3 -BOO counterexamples/test_sat_profile.py
python3 -BOO counterexamples/test_sat_batch.py
```

For the export controls, first compile both binaries using the flags below
and the [original build command](SAT.md#reproduce). The seven stream tests
check 42 small-domain matrices against individual queries and independent
domain counts, all 32 archived matrices, invalid ranges, altered ledgers,
a missing proof, incomplete prefixes, a query timeout and a worker error.
The last two preserve the first unresolved ordinal. The seven earlier
SAT and ledger tests also passed.

## Discovery and exact records

Python 3.13.5, GCC 14.2.0 and Z3 4.13.3 were used, with one solver worker
and no explicitly selected random seed. Install the optional solver as in
[SAT.md](SAT.md#reproduce); proof replay itself needs no solver.

```bash
g++ -O3 -std=c++20 -Wall -Wextra -Wpedantic -Werror \
  counterexamples/query_profiles.cpp -o counterexamples/runs/query_profiles
python3 -B counterexamples/sat_stream.py counterexamples/runs/stream-k3 3 91273 91529 --seconds 60
python3 -B counterexamples/sat_stream.py counterexamples/runs/stream-k4 4 88725 88981 --seconds 60
```

Use fresh output directories. Each directory contains `profiles.jsonl`,
`proofs.jsonl` (one independently checkable certificate per line), and a
manifest with range, status, commands, versions, source hashes, timings,
per-profile checked totals and worker exit status. Unknown or interrupted
results never advance the verified prefix. Potential candidates are saved
separately for immediate definition-level validation.

| Records | Benchmark | New pilot |
| --- | --- | --- |
| Connectivity 3 | [Manifest](evidence/stream-bench-k3/manifest.json) · [Proofs](evidence/stream-bench-k3/proofs.jsonl) | [Manifest](evidence/stream-pilot-k3/manifest.json) · [Proofs](evidence/stream-pilot-k3/proofs.jsonl) |
| Connectivity 4 | [Manifest](evidence/stream-bench-k4/manifest.json) · [Proofs](evidence/stream-bench-k4/proofs.jsonl) | [Manifest](evidence/stream-pilot-k4/manifest.json) · [Proofs](evidence/stream-pilot-k4/proofs.jsonl) |
