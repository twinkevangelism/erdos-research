# Search plan for orders 13 and 14

The initial order-13 search used repository revision
`099e6a40bb820ece1d9f9a7479789a630da315cb` on 12 December 2026.

1. For the pinned distinct-pair definition, seek an 83-clique among masks
   1 through 8191 inclusive (bit i−1 denotes i), and independently test
   Szabó's 82-set construction. Test candidate adjacency on singletons, pairs,
   longer APs, unequal gaps and empty intersections. Brute force small orders
   and compare n=9,10,11,12 to 39,48,58,69. No self-intersection constraint.
2. First pilot at most 10 minutes per search, deterministic single-thread
   workers. Split by the first mask in a total order, beginning with large
   cardinalities, then degree and mask. At each root extend by later common
   neighbors only. Prove the coloring, degree and branch partitions. Record
   completed roots, interruptions and skipped ranges. Use no symmetry by
   default. Treat any heuristic output only as a candidate.
3. If slow, prioritize a structural reduction for empty total intersection
   and a replayable certificate. Independently bound stars at these finite
   orders to avoid assuming a general conjecture. Verify errors fail closed
   under optimized Python. Formalize the graph bridge against the dependency
   pin, inspect axiom dependencies and distinguish written and computed steps.

## Execution decisions

The [literature review](SOURCES.md) located unrestricted reports through 15 and
nonstarred values through 13. The pivot was to the nonstarred decision
at 14. The individual pilots used 55 to 300 CPU seconds. After trial runs,
the unrestricted pass used minimum-degree removal and reflection, and the
nonstarred pass put supersets of seven-term progressions first. The exact
partitions and pruning obligations are in [SEARCH.md](SEARCH.md) and [CERTIFICATES.md](CERTIFICATES.md).
The latter includes the larger follow-up budget, modes and restarts.
The checker's predictions were made separately before solver results.
The source review was updated for Albayrak's equality-case results.
