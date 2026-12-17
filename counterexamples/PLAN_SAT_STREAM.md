# Remove SAT batch overhead

Issue 19. Keep the SAT mathematics, independent proof checker, historical
source files and archived certificates unchanged. Add a thin C++ adapter
that exports a half-open profile range in one canonical enumeration. Add
a Python runner using one persistent solver worker for a whole range.
Reset the SAT solver for every profile; share no learned clauses across
different matrices. Each exclusion still needs independent replay.

First compare exported matrices with individual queries on small complete
domains and the previous 32 profiles. Test invalid and out-of-domain
ranges. Replay the previous clause/proof and batch-ledger tests.

Benchmark the exact previous intervals [91257,91273) at connectivity three
and [88709,88725) at connectivity four. Preserve new proof bundles and
timings. Only if their combined time beats the recorded C++ 5.2304-second
baseline, try the next intervals **[91273,91529)** and **[88725,88981)**,
at order 14. Otherwise stop and record the failed optimization.

Use one worker, eight seconds and 1,000 refinements per profile, and a
20-second parent-enforced per-profile cap including proof production.
Each new interval has a 60-second total budget, including its query,
worker startup and replay; no scaling beyond these two intervals.
Stop each case at its first unresolved profile. Save candidates at once
and stop the campaign for independent definition-level validation.

Save the queried matrices and one JSON proof per line, plus exact
commands, versions, source hashes, exit/status information, times and the
verified contiguous interval. A separate solver-free bundle checker must
recompute the frontier, reject gaps and check every Boolean proof.
Unknown, timeout, interrupted and uncertified UNSAT outcomes remain open.
Do not advance a frontier from a started profile or a feasible relaxation.

The expected artifact is a reusable bounded runner, replayable proof
bundles and an honest same-domain benchmark. The written graph coverage
argument remains a dependency. No new Lean theorem is claimed.
