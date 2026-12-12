# Quadratic exception test plan

Continue the arbitrary-order question in [EXCEPTIONS.md](EXCEPTIONS.md).
The target is the stronger nonstarred bound $H$ with at most $n^2/250$
non-AP members missing some point. Try to lower the threshold below
2300, then deduce an independent eventual result using
[large-nonap.md](large-nonap.md). No priority claim is intended.

1. For the aligned steps combine a weighted version of the local charge
   in [MAXIMAL_GCD.md](MAXIMAL_GCD.md) with the shortest-avoider bound.
   Test both three-block and centred pair counts at sizes 0 through
   4999 in increasing order, then use an analytic tail. Include
   the cost of inactive steps by summing increments. Check the smallest
   spans directly. Separate the cases of one and several active steps.
2. For unaligned steps retain the prime-power reserve of
   [MIXED.md](MIXED.md). Test the two necessary inequalities for
   200 through 4999 in increasing order, taking every prime power up
   to the step limit and every feasible minimum size, or prove a
   monotone bound over that range. Include the case with no aligned
   step. Retain the last inconclusive order for each inequality.
3. For $n\ge5000$ check the normalized polynomial inequalities with
   rational arithmetic and independently with Z3. Use a deliberately
   overstrong target as a solver control. A solver result concerns the
   inequalities as encoded, not the underlying combinatorics.

Use one thread per check, no randomness and ten minutes per exploratory
run. This is a search for sufficient inequalities, not a family search.
A failed bound is not a counterexample. Record the proved ranges and
replay commands with the result.
