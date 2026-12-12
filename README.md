# Erdős Research

Mathematical arguments, Lean 4 proofs and reproducible computation for Erdős problems #137, #151 and #963.

![Lean](https://img.shields.io/badge/Lean-4.33.1-334155) ![Axiom audit](https://img.shields.io/badge/Audited_declarations-92-22863a) ![Conjectures](https://img.shields.io/badge/Unrestricted_conjectures-open-b31d28)

[Research inventory](RESEARCH.md) · [#151 results](problem151/README.md) · [Verification](problem151/VERIFICATION.md) · [Issues](https://github.com/twinkevangelism/erdos-research/issues) · [Collaboration](COLLABORATION.md)

This ledger describes research checkpoint [`fbee513`](https://github.com/twinkevangelism/erdos-research/commit/fbee513) on [`research/151-order50`](https://github.com/twinkevangelism/erdos-research/tree/research/151-order50), under review in [draft PR #8](https://github.com/twinkevangelism/erdos-research/pull/8). All three unrestricted problems remain open in this project.

## Status legend

| Status | Meaning |
| --- | --- |
| ✅ Formal theorem | Proved in Lean 4 and audited through `Verify.lean`. Dependencies are a subset of `propext`, `Classical.choice`, `Quot.sound`, with no `sorry` in the audited proof or its dependencies. |
| 🟡 Computational / Partial | A Lean framework with explicit hypotheses, deterministic computational evidence or certified interval arithmetic. The full accompanying claim is not a Lean theorem. |
| ⬜ Written argument | Complete human-readable proof with stated dependencies. Lean formalisation of the full claim and independent human peer review are pending. |
| 🔴 Open | An unresolved statement or active research frontier. |

Status applies to each stated result. A formal reduction can coexist with an open conjecture. Archived open statements retain their upstream placeholders as required by [AGENTS.md](AGENTS.md).

## Research portfolio

| Problem | ✅ Formal theorem | 🟡 Computational / Partial | Frontier |
| --- | --- | --- | --- |
| [#137 · Powerful products](problem137/README.md) | Criterion for products of exactly three consecutive positive integers. | Exhaustive exclusion for triples with largest member at most $2^{64}-1$, with independent checks. | 🔴 General lengths and values outside the search. |
| [#151 · Clique transversals](problem151/README.md) | Global coupling, triangle-free exterior and mixed-clique exclusions, neighborhood extension and structural reductions. | Certified entropy coefficient, Ramsey witnesses and deterministic profile exclusions. ⬜ Written proofs cover $n\le52$, $55\le n\le60$ and $n=66$. | 🔴 Orders 53–54, 61–65 and the unrestricted conjecture. |
| [#963 · Dissociated subsets](problem963/README.md) | Parity reductions for dissociated sets. | Exact finite maximum 24 on $[1,64]$, with an independent exhaustive audit. | 🔴 General problem and larger windows. |

## Erdős #151 results ledger

| Status | Result | Evidence |
| --- | --- | --- |
| ✅ | Global Coupling Identity. | [Coupling.lean](problem151/Coupling.lean) |
| ✅ | Triangle-Free Exterior Reduction and Mixed-Clique Exclusions. | [Exterior.lean](problem151/Exterior.lean) |
| ✅ | Exterior Neighborhood Extension Theorem. | [Neighborhood.lean](problem151/Neighborhood.lean) |
| 🟡 | $M(Q)\ge(c_*-o(1))q\log_2q$, with certified $c_*\in(1.232377608938216418,1.232377608938216419)$. | [Entropy proof](problem151/order50/RIGIDITY.md) · [Certificate and scope](problem151/order50/HARDENING.md) |
| 🟡 | Shearer dichotomy and $\Theta(q\log q)$ / single-neighborhood dense-exterior obstruction constructions. These identify limitations of the methods. | [Degree consequences](problem151/order50/HARDENING.md) · [Rigidity](problem151/order50/RIGIDITY.md) · [Neighborhood obstruction](problem151/order50/NEIGHBOR.md) |
| ⬜ | #151 through order 52. Exact maximum $n-10$ for $41\le n\le46$ and $n-11$ for $50\le n\le52$. | [Proof](problem151/order50/PROOF.md) · [Sources](problem151/order50/SOURCES.md) |
| ⬜ | Orders 55–60 using the 60-vertex Ramsey witness, and order 66 using the generalized Palomar star-and-square argument. | [Witness and interval](problem151/order50/FRONTIER.md) · [Recurrence](problem151/order50/RECURRENCE.md) |
| 🔴 | Order 54 has **3** remaining profiles, order 53 has **260**. Orders 61–65 remain open with $K_5$ and larger obstructions excluded in the $H=13$ branch. | [Current frontier](problem151/README.md#remaining-frontier) |

The root audit checks **92 declarations across the repository, including 89 for #151**. The pinned build completes 9,001 jobs. Analytical inputs and finite-order written arguments have the verification boundaries recorded on the [#151 page](problem151/README.md).

## Reproduce

Install Git and Elan, then run from a checkout of the research branch.

```sh
git clone --origin private-research --branch research/151-order50 https://github.com/twinkevangelism/erdos-research.git
cd erdos-research
lake exe cache get
lake build
lake env lean Verify.lean
```

The [toolchain](lean-toolchain) and [dependencies](lake-manifest.json) are pinned. Both verification commands exit successfully. The build reports inherited placeholder warnings in #137 and #963. The 92 audited declarations have no `sorryAx` dependencies. See the [verification guide](problem151/VERIFICATION.md) for expected output, computational commands and the separate seven-check Palomar audit. See [WINDOWS.md](WINDOWS.md) for platform setup.

## Repository guide

| Location | Purpose |
| --- | --- |
| [RESEARCH.md](RESEARCH.md) | Portfolio, provenance and current evidence. |
| [problem137/](problem137/) | Powerful-product criterion, search report and checks. |
| [problem151/](problem151/) | Structural theory, finite-order proofs and profile certificates. |
| [problem963/](problem963/) | Parity reductions, finite search and independent audit. |
| [Verify.lean](Verify.lean) | Exact theorem names and import-time axiom checks. |
| [AGENTS.md](AGENTS.md) · [COLLABORATION.md](COLLABORATION.md) | Proof standards, task ownership and independent review. |

## Contributors and attribution

[twinkevangelism](https://github.com/twinkevangelism) and [raysqrd](https://github.com/raysqrd), with substantial AI assistance. External mathematics and upstream contributors are credited in the individual reports. The layout uses compact result tables and links to proof scope and reproduction, following the presentation of [solved-conjectures](https://github.com/1337isnot1337/solved-conjectures).

Upstream Formal Conjectures files retain their original notices and the [Apache 2.0 license](licenses/Apache-2.0.txt).
