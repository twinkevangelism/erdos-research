# Witness-guided SAT prototype

**One profile excluded by an independently checked refutation.**
At order 14 and connectivity three, ordinal 91256 has rows
30,30,29,28,27,21,21,13,0 on five independent columns.
Five induced-tree witnesses and a one-node DPLL refutation exclude all
its row-edge assignments. The next unresolved ordinal at this checkpoint was **91257**.
No graph counterexample was found. The full case remains open.
See the [subsequent 32-profile batch](SAT_BATCH.md) for current resume points.

The [plan](PLAN_SAT.md) limits this experiment to one profile.
The [solver](sat_profile.py) uses Z3 4.13.3 only for discovery.
The [separate checker](check_sat_profile.py) uses Python's standard
library and checks both the graph witnesses and the complete Boolean
refutation. This is a finite computational certificate under the
existing written reduction. It has no Lean verification or priority claim.

## Constraints and coverage

Mark k+2 independent columns. Every edge among the remaining rows is
a Boolean variable, ordered lexicographically by its two vertex labels.
All cross edges are fixed by the matrix.

The base clauses impose minimum degree at least k. For a row needing
d more neighbors among q row-edge variables, every subset of q-d+1
variables must contain a true variable. If a row pair has more than
k exclusive column neighbors, its edge is forbidden by an induced
double star. If it has a common column and at least k exclusive
column neighbors, its edge is required: leaving it absent would
induce a tree on at least k+3 vertices. The strict cases can make
the base formula contradictory.

Each SAT model is inspected directly, then one of these clauses is added.

* For an induced tree on k+3 vertices, change at least one internal
  row-edge decision on those vertices. Fixed cross edges cannot change.
* For a cut of k-1 vertices, add a row edge crossing the disconnected
  partition after deleting that cut.
* For a spanning path, remove at least one internal row edge used by
  the path. Every graph containing those edges already contains the path.

Every valid counterexample survives these necessary clauses. A model
surviving all definition-level checks is independently screened before
being saved as a candidate. A raw solver UNSAT result remains unverified
unless a separate proof is produced and checked.

The DPLL producer records unit propagations, binary splits and conflicts.
The checker reconstructs the clauses from the matrix and graph witnesses.
It justifies each unit from a currently unit clause, checks both branches
of each split, and requires a false clause at every leaf. Its refutation
covers all Boolean assignments without relying on Z3.

## Reproduce

Checking the archived result requires only Python 3.11 or later.

```bash
python3 -BOO counterexamples/check_sat_profile.py \
  counterexamples/evidence/sat/n14-k3-91256-proof.json
python3 -BOO counterexamples/test_sat_profile.py
```

The checker reports 5 events, 47 clauses and 1 proof node. The tests
check clause persistence on 4,224 small graph models, proof mutations,
both verifier branches, satisfiable CNF and exhausted proof budgets.
The previous default search regressions also passed.

To query a matrix, build the normal C++20 search and use its new
query mode. Query output is JSON with no search-exclusion summary.

```bash
mkdir -p counterexamples/runs
g++ -O3 -std=c++20 -Wall -Wextra -Wpedantic -Werror \
  counterexamples/independent.cpp -o counterexamples/runs/independent
counterexamples/runs/independent 14 3 --query-profile 91256 \
  >counterexamples/runs/profile.json
```

The known small query at order 6, connectivity 1, ordinal 0 returns
rows 6,6,5. Querying ordinal 0 in the empty order-6 connectivity-two
domain correctly exits 2. Existing nonquery outputs are unchanged.

Optional regeneration uses the Python package z3-solver==4.13.3.0.

```bash
python3 -B counterexamples/sat_profile.py counterexamples/runs/profile.json \
  counterexamples/runs/refutation.json --seconds 120 --steps 1000
python3 -BOO counterexamples/check_sat_profile.py counterexamples/runs/refutation.json
```

The recorded refinement loop took 0.0852 seconds on Python 3.13.5,
excluding build, query and proof-production time. This is one profile,
with no claim of a general speedup. DPLL proof production has its own
30-second and 100,000-node caps. Statuses distinguish produced proofs,
unverified UNSAT, unknown, interruption and candidates.
