# Erdős research instructions

**[Campaign handoff · 13 December 2026](HANDOFF.md)** — New maintainer searches are paused. Existing collaborator work, including [draft #17](https://github.com/twinkevangelism/erdos-research/pull/17), remains independent. Read the handoff before treating any older plan as an assignment.

Read [research status](RESEARCH.md) and the assigned issue before beginning.
Use the [collaboration workflow](COLLABORATION.md) for task ownership, handoffs and review.

## Plan the search

- Start from the exact Lean statement and the original problem reference. Check
  the header, variants, known bounds and relevant literature before ranking targets.
- For a new computational round, shortlist up to ten open problems in finite
  combinatorics, Ramsey theory, graph coloring or Sidon sets that admit small
  counterexamples. Rank the top three by tractability and potential for a decisive
  result. The planner should hand off a written plan before implementation starts.
- State the target, inclusive parameter bounds, representation, search order,
  completeness argument, pruning invariants, control examples, and time budget.
  Use a separate planning and execution pass. The previous workflow used Astra
  for planning and Sol for implementation when those models were available.
- Keep the plan and material findings in the problem directory on the assigned
  branch. Use `runs/` for large raw outputs and `.scratch/` for local experiments.

## Run and audit

- Use C++20 bitboards or SAT when appropriate. For exploratory CPU sweeps,
  start with the existing 10–15 minute budget or the budget specified in the plan.
  Record exact commands, compiler, flags, bounds, seeds, thread count, elapsed
  time, and evidence of completion. Report which subranges timed out.
- Distinguish heuristics, completed exhaustive exclusions, and witnesses. State
  negative results with their exact bounds. If a sweep finds neither a witness
  nor a structural lead, record the result and hand off the next ranked target.
- Validate a witness with an independent brute-force checker derived from the
  raw definition, typically in Python, before formalizing it. Audit exhaustive
  searches with a mathematical coverage argument and an independently implemented
  check where feasible. Record each check's scope.

## Verify Lean proofs

- Preserve the original definitions, quantifiers and hypotheses. Prove a
  counterexample or disproof in a new declaration that implies or negates the
  exact original statement. Add reductions as separately named lemmas.
- New proofs must avoid `sorry`, `admit`, custom `axiom` declarations, `opaque`,
  `unsafe`, and compiler-trusting tactics such as `native_decide`. Preserve
  upstream open-problem placeholders in the archived statements.
- Build under the committed `lean-toolchain` and `lake-manifest.json`. Run
  `lake build` and `lake env lean Verify.lean` from the repository root.
  Add or update the axiom checks for each declaration claimed as proved.
- Inspect `#print axioms` in an importing module. A proved declaration may
  depend on a subset of `propext`, `Classical.choice` and `Quot.sound`. A file
  can build with unrelated upstream placeholders. Check the exact theorem and
  reject any reported `sorryAx`, compiler trust, or extra dependency.
- In the handoff, name the exact declaration, commit, build and axiom results.
  State separately which conclusions rely on an external computational search.
