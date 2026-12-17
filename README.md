# Graph counterexample search and Erdős research archive

**Start with [CURRENT.md](CURRENT.md) and [issue #19](https://github.com/twinkevangelism/erdos-research/issues/19).** The active maintainer project is finding finite graph counterexamples. **Refresh the shortlist next:** 133 is computationally checked through order 14, and 189/199 have bounded negative checkpoints. Preserve these results; code and evidence live in [counterexamples/](counterexamples/).

[WOWII 133 through order 14](counterexamples/C4FREE133.md) · [WOWII 189 family search](counterexamples/BLOWUPS189.md) · [Streamed SAT certificates](counterexamples/SAT_STREAM.md) · [Reproduction](CURRENT.md#resume-in-one-minute)

The maintainer’s [Erdős campaign](HANDOFF.md) is paused. Existing collaborator work on [draft #17](https://github.com/twinkevangelism/erdos-research/pull/17) remains independent.

## Erdős archive

Mathematical arguments, Lean 4 proofs and reproducible computation for Erdős #137, #151, #272, #864, #963 and #1206(ii) in number theory and combinatorics.

![Lean](https://img.shields.io/badge/Lean-4.33.1-334155) ![Axiom audit](https://img.shields.io/badge/Audited_declarations-154-22863a) ![Conjectures](https://img.shields.io/badge/Unrestricted_conjectures-open-b31d28)

[Research inventory](RESEARCH.md) · [#151 results](problem151/README.md) · [Verification](INTEGRATION.md#lean-coverage) · [Issues](https://github.com/twinkevangelism/erdos-research/issues) · [Collaboration](COLLABORATION.md)

This integration includes [pollendreams’ seven contributions](INTEGRATION.md) and the #151 campaign. The results below have different verification scopes. All six general questions remain open in this project.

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
| [#137 · Powerful products](problem137/README.md) | Criterion for products of exactly three consecutive positive integers. | Exclusions for triples and [four consecutive terms](problem137/FOUR.md) with largest member at most $2^{64}-1$. | 🔴 General lengths and values outside the search. |
| [#151 · Clique transversals](problem151/README.md) | Global coupling, triangle-free exterior and mixed-clique exclusions, neighborhood extension and structural reductions. | Certified entropy coefficient, Ramsey witnesses and deterministic profile exclusions. ⬜ Written proofs cover $n\le52$, $55\le n\le60$ and $n=66$. | Order 54 is [under review](problem151/order50/ORDER54.md). 🔴 Orders 53, 61–65 and the unrestricted conjecture. |
| [#272 · Arithmetic intersections](problem272/README.md) | Clique equivalence and structural lemmas. | Without a common point, exact maxima 79 at 13 and 92 at 14. At 15, the maximum is 106 when a member has size at least ten. | 🔴 [Remaining 15-point cases](problem272/FRONTIER.md) and the general formula. |
| [#864 · Weighted differences](problem864/README.md) | Weighted interval bound and explicit estimate. | The stability argument extends the core fraction threshold to 0.59977… under [extra hypotheses](problem864/DIFFERENCES.md). | 🔴 The conjectured leading constant in general. |
| [#963 · Dissociated subsets](problem963/README.md) | Parity reductions for dissociated sets. | [Exact maximum 24](problem963/WINDOW72.md) on $[1,B]$ for $27\le B\le72$, with an independent exhaustive audit. | 🔴 General problem and larger windows. |
| [#1206(ii) · Cubic sums](problem1206/README.md) | Uniform density criterion and $D(12,51)\le44/51$. | Starting at 12, the first gap occurs at 51. One set achieves $44/51$ versus $34/39$ with separate optimizers. | 🔴 Existence of a set of positive lower density. |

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
| ⬜ | Proposed order-54 proof. A residual edge bound and simultaneous deletion address all three profiles left by the earlier filters. The numeric value of $H(54)$ remains undetermined here. | [Argument and checks](problem151/order50/ORDER54.md) |
| 🔴 | At 53, a [proposed reduction](problem151/order50/MIXED53.md) leaves **3** marked profiles and the four-clique-free case. Orders 61–65 remain open with $K_5$ and larger obstructions excluded in the $H=13$ branch. | [Current frontier](problem151/README.md#remaining-frontier) |

The root audit checks **154 declarations across the repository, including 89 for #151**. The pinned build completes 9,008 jobs. Analytical inputs and finite-order written arguments have the verification boundaries recorded on the [#151 page](problem151/README.md).

## Reproduce

From this checkout, use Bash, Git, Python 3.11+, a C++20 compiler and Elan.

```sh
lake exe cache get
bash verify.sh
```

The [toolchain](lean-toolchain) and [dependencies](lake-manifest.json) are pinned. [The verification script](verify.sh) builds the project, checks the [named inventory](problem151/root_axioms.txt), runs the separate module audits and tests verifier failures. [Certificate replay commands](INTEGRATION.md#replay) are separate. The build reports inherited placeholder warnings in #137 and #963. The 154 audited declarations have no `sorryAx` dependencies. See the [verification guide](problem151/VERIFICATION.md) for expected output, computational commands and the separate seven-check Palomar audit. See [WINDOWS.md](WINDOWS.md) for platform setup.

## Repository guide

| Location | Purpose |
| --- | --- |
| [RESEARCH.md](RESEARCH.md) | Portfolio, provenance and current evidence. |
| [problem137/](problem137/) | Powerful-product criterion, search report and checks. |
| [problem151/](problem151/) | Structural theory, finite-order proofs and profile certificates. |
| [problem963/](problem963/) | Parity reductions, finite search and independent audit. |
| [problem272/](problem272/) · [problem864/](problem864/) · [problem1206/](problem1206/) | Arithmetic intersections, weighted differences and prefix density. |
| [Verify.lean](Verify.lean) | Exact theorem names and import-time axiom checks. |
| [AGENTS.md](AGENTS.md) · [COLLABORATION.md](COLLABORATION.md) | Proof standards, task ownership and independent review. |

## Contributors and attribution

[twinkevangelism](https://github.com/twinkevangelism) and [raysqrd](https://github.com/raysqrd), with substantial AI assistance. External mathematics and upstream contributors are credited in the individual reports. The layout uses compact result tables and links to proof scope and reproduction, following the presentation of [solved-conjectures](https://github.com/1337isnot1337/solved-conjectures).

Upstream Formal Conjectures files retain their original notices and the [Apache 2.0 license](licenses/Apache-2.0.txt).
