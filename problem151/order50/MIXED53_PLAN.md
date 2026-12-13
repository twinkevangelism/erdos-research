# Order 53 residual test plan

For [issue 7](https://github.com/twinkevangelism/erdos-research/issues/7),
test the order-54 argument against every row in [the compatibility
ledger](compatible53.txt). Keep that ledger unchanged. First establish
a bound for residual order 31 and handle the extra deficits. Prove the
exclusion for zero-fibre size at least 26 without relying on the census.

Then check the consequences for the remaining marked four-cliques.
Reuse the shared-slot assignments and simultaneous replacement test in
[compatible.py](compatible.py) with a necessary mixed edge budget.
Check the saturated six-pair and doubled-pair cases directly. Keep
the four-clique-free branch separate. The target is a necessary condition,
with a reproducible list of survivors, not a decision on realizability.

The input has 260 rows and 4,666 distinct labels. Each assignment is a
bit per pair of slots sharing exactly two anchors. Count multiplicity
by independent permutation of the four labels. Require monotone removal,
a stable final pass and unchanged input. Use exact integers and a single
thread, no randomization. Budget 60 seconds for the first pass and verify
every small inequality independently before relying on it.
