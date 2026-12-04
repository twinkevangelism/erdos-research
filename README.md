# Erdős Research

Independent, collaborative investigations into open Erdős problems using mathematics, formal verification and reproducible computation.

![Lean](https://img.shields.io/badge/Lean-4-334155) ![Languages](https://img.shields.io/badge/Computation-C%2B%2B%20%7C%20Python-475569) ![Method](https://img.shields.io/badge/Research-AI--assisted-475569)

[Research inventory](RESEARCH.md) · [Open tasks](https://github.com/twinkevangelism/erdos-research/issues) · [Collaboration](COLLABORATION.md) · [Verification standards](AGENTS.md)

## Research portfolio

| Problem | Area | Results and scope | Status |
| :--- | :--- | :--- | :--- |
| [#137](https://www.erdosproblems.com/137) · [Report](problem137/README.md) | Number theory | Formal criterion for powerful products of three consecutive integers; exhaustive computational exclusion through endpoint $2^{64}-1$. | Partial result |
| [#151](https://www.erdosproblems.com/151) · [Research](problem151/README.md) | Graph theory, Ramsey theory | Formal structural reductions and computational certificates targeting counterexamples on 41 vertices. | Active |
| [#963](https://www.erdosproblems.com/963) · [Report](problem963/README.md) | Additive combinatorics | Formal parity reductions; exact finite maximum of 24 for subsets of $[1,64]$ avoiding dissociated six-element subsets. | Partial result |

These are scoped results, not claims that the original conjectures have been solved. The table summarises merged research; newer work and open proof obligations are tracked in the [issues](https://github.com/twinkevangelism/erdos-research/issues) and [pull requests](https://github.com/twinkevangelism/erdos-research/pulls).

## Approach

We combine independent reasoning, AI-assisted research with Codex CLI, computational experiments and machine-checked proofs. Each investigation starts from the original problem statement and relevant literature, develops mathematical reductions or searches, and records the evidence needed for another researcher to check the result.

| Evidence | Standard |
| :--- | :--- |
| Formal theorem | Exact Lean declaration, pinned dependencies, successful build and axiom audit. |
| Computational result | Explicit search bounds, coverage argument, reproducible commands and independent checks where feasible. |
| Written argument | Precise hypotheses, proof and dependencies; independent review tracked separately. |
| Exploratory result | Heuristics, proposed lemmas and incomplete searches are clearly marked as such. |

See [AGENTS.md](AGENTS.md) for the full proof and search standards. A passing build alone is not evidence that every conjecture or accompanying computational claim is proved.

## Repository guide

| Location | Purpose |
| :--- | :--- |
| [problem137/](problem137/) | #137 report; original proof and search sources remain at the root for compatibility. |
| [problem151/](problem151/) | #151 formal reductions, search programs, research notes and evidence. |
| [problem963/](problem963/) | #963 parity proof, computational search and audit. |
| [RESEARCH.md](RESEARCH.md) | Detailed research inventory and provenance. |
| [Verify.lean](Verify.lean) | Import-time axiom audits for proved declarations. |
| [COLLABORATION.md](COLLABORATION.md) | Task ownership, branches, handoffs and review. |
| [WINDOWS.md](WINDOWS.md) | Windows setup and reproduction guidance. |

New investigations can add a dedicated problem directory, a report, and a portfolio entry without changing the overall layout.

## Reproduce and contribute

With repository access, Git and Elan installed:

```sh
git clone --origin private-research https://github.com/twinkevangelism/erdos-research.git
cd erdos-research
lake exe cache get
lake build
lake env lean Verify.lean
```

Lean and dependency versions are pinned in [lean-toolchain](lean-toolchain) and [lake-manifest.json](lake-manifest.json). Problem-specific reports contain the additional tools, exact computational commands and scope of the experiments. See the [Windows guide](WINDOWS.md) for platform-specific setup.

Claim a task in an issue, work on a separate branch, preserve reproducible evidence, and open a pull request for independent review. See the [collaboration workflow](COLLABORATION.md) before starting a research session.

## Contributors

- [twinkevangelism](https://github.com/twinkevangelism)
- [raysqrd](https://github.com/raysqrd)

An independent project undertaken out of curiosity about mathematics, with substantial AI assistance. References and upstream attribution are recorded in individual research reports. Upstream Formal Conjectures files retain their original notices; see [Apache 2.0 license](licenses/Apache-2.0.txt).
