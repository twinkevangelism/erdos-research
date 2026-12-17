# Small SAT batch

Issue 19, following the checked one-profile experiment in PR 26.
Use the same order-14 matrix enumeration and necessary clauses, without
changing the solver, checker, or canonical ordering.

The complete requested domain is connectivity three ordinals
**[91257,91273)** and connectivity four ordinals **[88709,88725)**.
These are half-open ranges of 16 profiles each. Query and solve one profile
at a time, alternating cases. The first profile of each case is the
representative benchmark. There are at most 36 Boolean row-edge variables.

Allow 120 seconds total wall time, one worker, including queries and replay.
Each query has at most 12 seconds; each solver process has at most 20
seconds, with an eight-second refinement budget and 1,000 iterations.
The process cap also limits proof production. Stop a case at its first
unverified result; never skip a gap when advancing a resume point.
Do not scale this batch beyond these bounds.

Replay the existing SAT tests first. For each profile preserve the queried
matrix, solver output, and independently checked proof. Check that the
matrix identity and solver profile agree before accepting a certificate.
The manifest records exact exit codes, completed intervals, source hashes,
versions, commands, and timings. Unknown, interrupted and unverified
results remain unresolved. A candidate takes priority over further search.

An exclusion covers every Boolean row-edge assignment for that fixed
matrix, by the existing written coverage argument and the independently
checked clauses and DPLL proof. It does not resolve either full case.
The expected artifact is a small certificate collection and replay ledger,
with an updated handoff only for contiguous, verified intervals.

After the SAT batch, cross-check these same two intervals with the existing
C++ search and its previously checked optional pruning flags. Cap each
replay at 20 seconds. Record commands, timings and exit codes separately;
this adds no new search domain and does not replace certificate replay.
