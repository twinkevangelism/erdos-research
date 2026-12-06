# Erdős #151 — Clique transversals

**Order 41:** Exact maximum clique transversal number 31. **Independent human review:** Pending. The unrestricted Erdős conjecture remains open.

[Problem statement](https://www.erdosproblems.com/151) · [Research issue #3](https://github.com/twinkevangelism/erdos-research/issues/3)

## Research objective

Every 41-vertex graph has a free ten-set, a vertex subset containing no entire globally maximal clique of size at least two. A triangle-free induced subgraph of Exoo’s circulant attains transversal number 31. The private [LaTeX manuscript](../papers/151/order41.tex) and [reviewer brief](../papers/151/REVIEW.md) give the proof, attribution and remaining review obligations.

## Results and evidence

| Topic | Evidence |
| --- | --- |
| Search formulation and calibration | [Plan](PLAN.md) · [Results](RESULTS.md) |
| Formal reductions | [SearchReduction.lean](SearchReduction.lean) · [Structure.lean](Structure.lean) · [FourExtensions.lean](FourExtensions.lean) |
| Order-41 structural constraints | [Research note](OMEGA4.md) · [Further reductions](REDUCTIONS.md) |
| Clique-number-five exclusion argument | [Written proof and dependencies](CLIQUE5.md) |
| Bounded incremental SAT experiments | [Replay data](incremental_probe.json) · [Implementation](incremental_probe.py) |
| Marked-K₄ profiles | [All 92 profiles excluded](CLIQUE4.md) · [Joint residual realizability and RUP certificates](SHARED_RESIDUALS.md) · [17- and 18-edge exclusions](EIGHTEEN.md) · [15- and 16-edge exclusions](SIXTEEN.md) · [Closure of the 13-zero profile](FOURTEEN.md) · [Wedge bounds and exclusion of all remaining pure profiles](WEDGES.md) · [Exclusive-support deficit bounds](EXCLUSIVE.md) |

For the latest unmerged results, see [issue #3](https://github.com/twinkevangelism/erdos-research/issues/3) and the [realizability branch](https://github.com/twinkevangelism/erdos-research/tree/research/151-realizability). The earlier checkpoint is preserved on the [search-design branch](https://github.com/twinkevangelism/erdos-research/tree/research/151-search-design).

## Reproduction

Use the [clean-checkout instructions](../papers/151/REPRODUCE.md) and the [unified verifier](verify_order41.sh) for the three proof components. For the local Lean reductions alone:

```sh
lake build
lake env lean Verify.lean
```

See the individual research notes for computational reproduction commands, assumptions, bounds and certificate checks. A successful Lean build verifies the stated formal declarations, not every accompanying computational claim.

The [order-41 audit](AUDIT.md) combines the local exclusions with the externally checked Palomar K₄-free theorem to obtain the conjectured bound at this order. The general conjecture remains open. See the [preliminary manuscript](../papers/151/README.md) for the proof inventory and dependencies.
