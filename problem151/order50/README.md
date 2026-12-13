# Erdős #151 campaign index

Research checkpoint [`fbee513`](https://github.com/twinkevangelism/erdos-research/commit/fbee513), tracked in [issue #7](https://github.com/twinkevangelism/erdos-research/issues/7) and [PR #8](https://github.com/twinkevangelism/erdos-research/pull/8), integrated via [PR #16](https://github.com/twinkevangelism/erdos-research/pull/16). This directory's historical name reflects the original order-50 target. It now includes the unrestricted structural campaign and the finite frontier through order 66.

[Current results ledger](../README.md) · [Verification guide](../VERIFICATION.md) · [Root audit](../../Verify.lean)

## Results and evidence

| Status | Component | Read or run |
| --- | --- | --- |
| ✅ | Global coupling and exact common hitting costs. | [Coupling.lean](../Coupling.lean) · [Written formulation](COUPLING.md) |
| ✅ | Triangle-free exterior and mixed-clique exclusions. | [Exterior.lean](../Exterior.lean) · [Audit and hypotheses](HARDENING.md) |
| ✅ | Exterior neighborhood extension. | [Neighborhood.lean](../Neighborhood.lean) · [Degree argument and limitations](NEIGHBOR.md) |
| 🟡 | Certified entropy coefficient and conditional analytical interfaces. | [Rigidity and entropy](RIGIDITY.md) · [Rational certificate](entropy_interval.py) · [AnalyticInputs.lean](../AnalyticInputs.lean) |
| 🟡 | Shearer dichotomy and obstruction constructions. | [HARDENING.md](HARDENING.md) · [RIGIDITY.md](RIGIDITY.md) · [NEIGHBOR.md](NEIGHBOR.md). General existence arguments remain written mathematics. |
| ⬜ | #151 through order 52 and exact maxima on 41–46 and 50–52. | [Main proof](PROOF.md) · [Attribution and sources](SOURCES.md) |
| ⬜ | Orders 55–60 and order 66. | [H=12 extension](NEXT.md) · [Witness and interval](FRONTIER.md) · [Generalized Palomar recurrence](RECURRENCE.md) |
| ⬜ | Order 54 proof candidate, independent of the archived profile census. | [Proof](ORDER54.md) · [Mixed cost](MIXED_COST.md) · [Six pairs](PRISM.md) · [Controls](check_order54.py) |
| 🔴 | Order 53 has three marked profiles after the new written reduction, plus the four-clique-free case. Orders 61–65 remain open with $K_5+$ excluded in the $H=13$ branch. | [Order 53 proof obligations](MIXED53.md) · [Other orders](NEIGHBOR.md) |

Independent human review of the combined written proofs is pending. The badge meanings and exact finite maxima appear on the [#151 results page](../README.md).

## Proof and data map

| Task | Files and scope |
| --- | --- |
| Start with the mathematical reduction | [PROOF.md](PROOF.md), [COUPLING.md](COUPLING.md) |
| Check residual density dependencies | [AGGREGATE.md](AGGREGATE.md), [DENSITY.md](DENSITY.md), [SPARSE.md](SPARSE.md) |
| Reproduce the order-50 census | [CENSUS.md](CENSUS.md), [census.py](census.py), [census.tsv](census.tsv) |
| Reproduce the old 53–54 swap checkpoint | [FRONTIER.md](FRONTIER.md), [swaps.py](swaps.py), [iterated53.txt](iterated53.txt), [iterated54.txt](iterated54.txt) |
| Narrow 260 order-53 profiles to 11 by projection, then three by link bounds | [Mixed residuals](MIXED53.md), [projection](mixed53.py), [pair slots](PAIRS53.md), [controls](check_pairs53.py) |
| Reproduce the archived overlap filters | [compatible.py](compatible.py), [compatible53.txt](compatible53.txt), [compatible54.txt](compatible54.txt) |
| Reduce ten order-54 profiles to three | [pair_budget.py](pair_budget.py) and its argument in [NEIGHBOR.md](NEIGHBOR.md) |
| Reproduce the five-clique trace domain at 61–65 | [five_jump.py](five_jump.py) and the concluding density argument in [NEIGHBOR.md](NEIGHBOR.md) |
| Check the entropy interval | [entropy_interval.py](entropy_interval.py) |
| Check the 60-vertex witness | [frontier.py](frontier.py), [ramsey60.txt](ramsey60.txt) |
| Check definitions on small graphs | [controls.py](controls.py), [coupling_controls.py](coupling_controls.py) |
| Reproduce the external Palomar proof | [SOURCES.md](SOURCES.md), [replay_external.sh](replay_external.sh), [VerifyExternal.lean](VerifyExternal.lean) |

The archived compatible ledger at 54 has ten rows. The subsequent pair budget leaves three, so the ledger's row count alone is not the final result. Each ledger retains its initial edge windows. None supplies a realized counterexample.

## Verification boundary

At `fbee513`, `lake build` completed 9,001 jobs and `Verify.lean` audited 92 repository-wide declarations, including 89 for #151. Every audited proof uses a subset of `propext`, `Classical.choice`, `Quot.sound`. The seven Palomar adapter declarations are checked separately. Inherited open-statement warnings remain in the root build.

The declarations in [Order50](../Order50.lean), [Deletion](../Deletion.lean), [Excess](../Excess.lean) and [Aggregate](../Aggregate.lean) establish the stated structural and arithmetic lemmas with their explicit hypotheses. The full profile classifications, graph-density conclusions and combined finite-order results retain written or computational steps. The [verification guide](../VERIFICATION.md) supplies commands, expected output and the precise analytical boundary.

The original order-41 package and its review history remain intact in [papers/151](../../papers/151/README.md) and [problem151/AUDIT.md](../AUDIT.md). Earlier checkpoints and notes describe their own domains; the current frontier is recorded above.
