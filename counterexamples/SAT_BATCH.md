# First checked SAT batch

**Later checkpoint:** the [streamed runner](SAT_STREAM.md) removes the
batching overhead and excludes 512 further profiles. See that page and
[CURRENT.md](../CURRENT.md) for the latest frontier and next target.

**32 more order-14 profiles excluded; no counterexample found.**
The [fixed plan](PLAN_SAT_BATCH.md) continued from PR 26, with one worker
and a 120-second search budget. Both requested intervals completed.

| Connectivity | Independently checked interval | Next unresolved | Tree events | Proof nodes |
| ---: | --- | ---: | ---: | ---: |
| 3 | [91257,91273) | **91273** | 0 | 16 |
| 4 | [88709,88725) | **88725** | 6 | 16 |

Together with the previous checkpoints these establish computational
prefixes [0,91273) and [0,88725), under the existing written coverage
reduction. Both full cases remain open. There is no new Lean theorem
or priority claim.

Each of the 32 certificates closes by unit propagation. The connectivity
three sample needed only the base clauses. The connectivity four sample
needed six additional induced-tree witnesses in total. This sample mainly
tests easy exclusions; it does not establish performance on difficult
profiles or a speedup over the existing C++ search.

## Replay without a solver

The [batch checker](check_sat_batch.py) imports the existing independent
graph and Boolean proof checker, never the SAT solver. It recomputes both
contiguous prefixes, compares matrix identities and query outputs with the
certificates, checks source hashes, and rejects missing or reordered
profiles and incorrect resume points.

```bash
python3 -BOO counterexamples/check_sat_batch.py \
  counterexamples/evidence/sat-batch-dec17
python3 -BOO counterexamples/test_sat_batch.py
python3 -BOO counterexamples/test_sat_profile.py
```

The checked totals are 626 clauses, six graph witnesses and 32 proof nodes.
The batch tests also reject nine altered ledgers, check that an
incomplete case preserves its first unresolved ordinal, and check the
C++ cross-check records. The existing clause and proof tests still pass.

## Discovery and provenance

The [manifest](evidence/sat-batch-dec17/manifest.json) records every exact
command, exit code, matrix, proof identity, source hash and per-profile
time, plus compiler and Python versions. Small input matrices and
certificates are beside it. Discovery used Z3 4.13.3; replay needs only
the Python standard library.

After installing the optional solver and building the binary as in
[SAT.md](SAT.md#reproduce), regenerate into a fresh directory:

```bash
python3 -B counterexamples/sat_batch.py counterexamples/runs/sat-batch-replay
python3 -BOO counterexamples/check_sat_batch.py counterexamples/runs/sat-batch-replay
```

The recorded batch took **36.4957 seconds**, including repeated matrix
queries, Python process startup, proof production and independent replay.
The solver's recorded refinement loops totaled only 0.0174 seconds;
that figure excludes its setup and proof production. Querying each matrix
separately repeats enumeration of its entire preceding prefix.

The [C++ cross-check](evidence/sat-batch-dec17/baseline.json) used the
same compiled binary and the existing optional pruning flags on these
exact intervals. Both processes exited zero, completed 16 profiles and
reported zero candidates. Connectivity three took 0.3609 seconds and
connectivity four took 4.8695 seconds, **5.2304 seconds combined**.
These separately capped replays followed the SAT run.

The current SAT workflow is slower on this sample. Retain C++ for sweeps;
before further SAT batching, query a range in one enumeration and reuse
the solver process. Preserve independent proof replay. Do not extrapolate
this easy sample to the unresolved domains.
