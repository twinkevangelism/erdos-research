# WOWII 133: complete small C4-free cases

Issue 19. Ranked targets for this round: 133 first; retain the completed
189 family and partial 199 cases as checkpoints, not repeat searches.
The exact current statement uses the real average neighborhood independence
number, **without a floor**, and induced-path vertex counts. In a C4-free
graph the target is an induced path with at least
radius + ceil((2m−3t)/n) vertices, where t is the triangle count.
The identity follows because every open neighborhood induces a matching.

Rechecked upstream at revision cd7eb4d653bce6ebc93280bd447895372ae17fc3.
The [main statement](https://github.com/google-deepmind/formal-conjectures/blob/cd7eb4d653bce6ebc93280bd447895372ae17fc3/FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean)
is open. [Recorded partial results](https://github.com/google-deepmind/formal-conjectures/pull/9230)
cover graphs with a C4, trees, radius at most one, and a global C4-free
bound. Search snippets about floor(average) address a different statement;
do not use them as pruning rules or make priority claims.

## Finite domain and representation

Use nauty 2.9.3 geng with -cf to generate one representative of every
connected C4-free graph at orders **11 and 12**, including triangles and
chorded-cycle checks. The generator's completeness is an external published
algorithm dependency, not inferred from accepting its output. Cite McKay
and Piperno and preserve the official source URL, archive hash, build
details, executable hash and exact commands. Build locally in .scratch.

A C++20 bitset program decodes graph6, independently rejects disconnected
or non-C4-free input, computes radius by BFS and the exact integer target,
and exhaustively searches induced-path extensions until finding a
sufficient path. A found path is a constructive exclusion. Failure saves
the full graph and halts for independent candidate validation.

A separate C++ program reads graph/path certificates, uses an adjacency
matrix and Floyd–Warshall radius, enumerates independent subsets of every
neighborhood, and checks all path adjacencies/nonadjacencies and distinct
vertices. It must verify every generated graph, not only samples. Match
counts and successful exit statuses across generator, search and verifier.

## Controls and budgets

First run all connected C4-free graphs of orders 2–9 as controls, and independently
verify generator orbit coverage against direct labelled enumeration at
order six. Include C5 and Petersen equality examples. Mutation tests must
reject repeated vertices, nonpaths, insufficient paths and C4 input.
Use the existing Python induced-path controls as well.

Benchmark order 10 with a 20-second search cap and a separate 20-second
verification cap. Only proceed if both complete. Cap each order-11/12
generation-plus-search at 120 seconds, with 120 seconds for independent
certificate verification. One search worker, deterministic ordering, no
seed. Initially attempt no larger order without a documented extension.
Use bounded graph records in
memory; retain raw certificates under ignored runs/ and archive hashes,
small controls and exact ledgers. Record timeouts or interruptions as
partial, without a full-order exclusion.

Save any candidate as graph6 plus the complete edge list. Independently
test its radius and local independence numbers, then enumerate target-size
vertex subsets directly for an induced path. Stop further cases until
validated. No solver model or heuristic failure is a counterexample.

Expected artifact: reproducible complete-order or explicitly partial
records, independently replayed path certificates, controls, source and
generator provenance. These are computations under written reductions,
not Lean proofs. Keep the toolchain and previous research unchanged.

## Second phase justified by the benchmark

The first complete order-12 run generated and searched 120,221 graphs
in 0.2652 seconds and independently verified all certificates in 0.4652
seconds. After the mutation tests, extend this round to orders **13 and
14**, keeping the same 120-second cap for each generation/search and
independent-verification stage. Do not attempt order 15 or higher.
Repeat the smaller cases with the final source hashes, retain the first
run locally, and publish only the final exact scope and times. These
observations justify the extension; they are not a general speed claim.
