# Erdős 151 • order 50 research log

Private [issue 7](https://github.com/twinkevangelism/erdos-research/issues/7) and [draft PR 8](https://github.com/twinkevangelism/erdos-research/pull/8). The branch is stacked on a01ffd4 to isolate the review diff from PR 6. No newer independent result was posted on the parent issue during this pass. Human review is pending.

## Unrestricted reduction and verification

The [verification report](HARDENING.md) covers the [common hitting costs and triangle core](COUPLING.md), the [entropy estimate](RIGIDITY.md) and the new Lean proofs. The earlier 66-declaration audit below is the baseline for this extension.

## Reading order

1. [Main proof](PROOF.md). A deletion-minimal graph forces distinct exterior signatures at every anchor. The resulting lower bound on repeated incidences contradicts the full-support bound for every higher clique in a minimal counterexample through order 52. The maximum at 50 is 39. The two uncertain jumps are handled without determining the Ramsey numbers.
2. [Evidence and commands](SOURCES.md). The direct checks and [two censuses](CENSUS.md) were checkpointed at 9b309a7. The main written proof and the separate Palomar replay were checkpointed at 3cf0c4c.
3. [Aggregate inequalities](AGGREGATE.md) and [residual density](DENSITY.md). These give a separate five-clique exclusion and handle the overlooked matching at order 28. The proposed 72-edge bound fails at order 25. The exact values at 25–27 are 65, 73 and 85.
4. [Sparse extension](SPARSE.md) and [next jump](NEXT.md). Additional written claims for review are equality of the two edge minima for every free cap through seven, and the conjectured inequality whenever H(n)=12 and n≥55. The latter uses the six-repeat classification, the residual prices at 33–35 and the individual slot bound. Check the shared-slot savings and active ownerships in the 25-zero case independently. Orders 53–54 with H=12 and the unrestricted problem remain unresolved here.

## Verification boundary

The root build passed under 4.33.1 with the committed dependency pins. The cached Formal Conjectures checkout at f606af1 had a local change only to AGENTS.md. Archived placeholders in unrelated files still generate warnings. The import audit in [Verify.lean](../../Verify.lean) lists every exact name. All 66 reports had only permitted dependencies. The seven [external reports](VerifyExternal.lean) passed separately.

* [Order50](../Order50.lean) proves induced monotonicity, the full-support bound, the exterior and link reductions, the unconditional six-clique exclusion, the transfer from free ten at 41 and the Ramsey upper bound at 50, and sharp interval propagation with witness hypotheses.
* [Deletion](../Deletion.lean) proves the exact safe-edge criterion and the two sufficient tests. [Excess](../Excess.lean) proves minimizer existence, signature injectivity, the uncovered-pair condition, propagation from a seed, the upper excess bound and the conditional numerical obstruction. The seed and pair-only arguments, logarithmic refinement and table composition are written mathematics.
* [Aggregate](../Aggregate.lean) checks the arithmetic elimination and repeated-crossing correction with explicit input inequalities. The identification of graph quantities, profile classification and the density proofs are written. No Lean declaration here claims an unconditional proof of the full paper.

The order-41 certificate package remains available for independent reproduction. The shorter proof uses its basic free-set reductions and replaces the computational high-clique argument.
