# Computational plan for the finite prefix test

For positive elements only, retain all unordered pairs, including equal
entries. The target is the maximum over subsets of [1,N] with distinct
pair sums of cubes of the minimum density over M through N inclusive.
Start at M = 12 and N = 12, 16, 32, 64. Use N < 12 as a no-conflict
control and the 1729 equality at N = 12 as a first obstruction. Extend
to N = 128 and 256 as time permits. Compare against separately optimized
prefixes by finding their lower witnesses, or equivalently by checking
all prefixes against the next larger attainable density for the joint
problem. Only prefixes at a new collision or the first prefix need be
checked for separate optima. In between, every new integer is free and
the separately optimized density is nondecreasing. To test a single
density, a witness for an endpoint also works back to the first earlier
prefix with the same omission budget by restriction.

Build the list of every equal-sum pair of distinct pairs and take the
sorted support of each as a conflict. Represent omission sets and conflicts
as integer masks or index sets. Test candidate rational densities k/m,
0 ≤ k ≤ m and M ≤ m ≤ N. At density p/q, each prefix j allows at most
floor(j*(q-p)/q) omitted vertices. For a lower bound find any hitting set
of the conflicts satisfying all budgets. For an upper bound try to exclude
the immediate successor. Branch on a remaining conflict by omitting one
vertex in all possible ways. Different branches may overlap. Stop if
already spent omissions plus a packing of disjoint remaining conflicts
in a prefix exceeds that prefix's budget. A fractional packing with
independently checked integer weights or a more compact branching rule may
be added for larger cases. Use deterministic choices, one thread and up
to 10 minutes total for the first pass, recording exact commands, time
and any exceptions to full coverage. Verify output in a separate checker.
