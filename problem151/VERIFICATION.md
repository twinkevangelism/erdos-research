# Verification and reproduction

This guide describes research checkpoint [`fbee513`](https://github.com/twinkevangelism/erdos-research/commit/fbee513) and the documentation replay on 2026-12-12. All commands run from the repository root unless specified otherwise. Follow [AGENTS.md](../AGENTS.md) for proof and search requirements.

## Setup

Install Git, Python 3 and Elan. The recorded Python runs use 3.13.5. Use the campaign branch to include the current proofs and ledgers.

```sh
git clone --origin private-research --branch research/151-order50 https://github.com/twinkevangelism/erdos-research.git
cd erdos-research
lake exe cache get
```

[lean-toolchain](../lean-toolchain) pins Lean 4.33.1. [lake-manifest.json](../lake-manifest.json) pins dependencies, including Formal Conjectures commit `f606af160664c5a10952e9a957b100a1cd45bbeb`. A checkout of `fbee513` reproduces the research baseline before this documentation update.

## Lean build and axiom audit

```sh
lake build
lake env lean Verify.lean
```

| Check | Expected outcome |
| --- | --- |
| Root build | Exit 0, 9,001 build jobs on the pinned configuration. |
| Root axiom audit | Exit 0, 92 distinct reports, with no extra axioms or `sorryAx`. |
| Allowed dependencies | Any subset of `propext`, `Classical.choice`, `Quot.sound`. |
| New theorem code | No `sorry`, `admit`, custom axioms, `unsafe`, `native_decide` or compiler-trusting shortcuts. |

The [importing audit module](../Verify.lean) checks **89 declarations in `Erdos151`, one in `Erdos137` and two in `Erdos963`**. Its imports include the current modules directly or transitively. In particular it audits `global_coupling`, `zeroFibre_coupling`, `triangle_free_exterior`, `canonical_exterior`, `CoversTriangles.split`, `CoversTriangles.neighborhood_gain`, `high_degree_gain` and `neighborhood_exclusion`.

The root build is **not warning-free**. It replays seven inherited open-statement placeholder warnings in `137.lean` (lines 37, 140, 152) and `problem963/Parity.lean` (lines 67, 81, 106, 190). Those declarations are outside the audited proved results. In the recorded local checkout Lake also reports a pre-existing `AGENTS.md` change in its Formal Conjectures dependency. A clean dependency checkout need not show that warning. These facts are preserved under the instruction to retain upstream placeholders. The audit of each claimed theorem establishes the proof dependency boundary.

## Formalization boundaries

| Module | Verified scope |
| --- | --- |
| [Coupling.lean](Coupling.lean) | Finite maxima, attained hitting costs, the common coupling identity and its zero-fibre specialization. `beta_eq_compl_transversal` connects the definitions to the objective. |
| [Exterior.lean](Exterior.lean) | Mixed-clique exclusions, induced core maximality, the split equivalence and the exact exterior maximum. |
| [Neighborhood.lean](Neighborhood.lean) | Optimal compatible core gain for a whole exterior neighborhood, existence of a vertex meeting the average degree, and the strict numerical exclusion criterion. |
| [AnalyticInputs.lean](AnalyticInputs.lean) | Entropy aggregation and threshold conversion given explicit entropy and uniform-bound inputs. Transfer of an assumed Shearer estimate. The numerical constant and external analytical estimates are not proved here. |
| Earlier modules | Structural, deletion and arithmetic statements listed individually in `Verify.lean`. Some have explicit numerical, witness or external-theorem hypotheses. |

No audited declaration asserts an unconditional proof of the unrestricted conjecture or the complete collection of written finite-order results.

## Deterministic controls

```sh
timeout 60s python3 problem151/order50/entropy_interval.py
timeout 60s python3 problem151/order50/coupling_controls.py 300
timeout 60s python3 problem151/order50/frontier.py
```

| Command | Expected evidence |
| --- | --- |
| `entropy_interval.py` | Exact rational enclosure of the optimizer and $1.232377608938216418<c_*<1.232377608938216419$. |
| `coupling_controls.py 300` | Seed 151; 300 graphs, 889 cliques, 1,810 caps, 86,176 splits, 1,132 unsafe incidences and 784 neighborhood tests. Includes invalid triangle partitions as negative controls. |
| `frontier.py` | A 60-vertex triangle-free graph with 349 edges and independence 12, checked by two searches. Replay of all 21 archived orbits / 144 labels with zero survivors. |

These are deterministic checks of the defined domains. Randomly generated controls at a fixed seed are not exhaustive over all graphs. The rational interval certificate does not formalize the entropy argument in Lean. See [HARDENING.md](order50/HARDENING.md) for the uniform estimate and analytical provenance.

## Current profile exclusions

```sh
timeout 60s python3 problem151/order50/swaps.py 54 53
timeout 60s python3 problem151/order50/compatible.py 54 53
timeout 60s python3 problem151/order50/pair_budget.py --pilot
timeout 60s python3 problem151/order50/pair_budget.py
timeout 60s python3 problem151/order50/five_jump.py 8
timeout 60s python3 problem151/order50/five_jump.py 10
```

| Stage | Order 53 | Order 54 |
| --- | --- | --- |
| Archived swap fixed point | 318 orbits / 5,822 labels | 69 orbits / 1,110 labels |
| Compatible overlapping cliques | 260 orbits / 4,666 labels | 10 orbits / 66 labels |
| Joint pair budget | Not applied at this order | 3 orbits / 11 labels |

The pair-budget pilot leaves zero of the three tested eight-repeat profiles. The full output lists `(6,24,0000)`, `(6,25,0001)`, `(7,25,0000)`. The five-clique pilot at cost 8 has no records. Cost 10 has 48 labelled multisets with triple-count distribution 0, 3, 4, 5 and multiplicities 1, 20, 15, 12. The [written density argument](order50/NEIGHBOR.md#five-clique-exclusion-at-6165) excludes them in the $H=13$ branch at orders 61–65.

The saved compatible ledgers contain initial edge windows, not fully realized graphs. The complete filtering domains and coverage arguments are in [FRONTIER.md](order50/FRONTIER.md) and [NEIGHBOR.md](order50/NEIGHBOR.md). Their mathematical interpretation awaits independent review.

## External Palomar proof

The seven external declaration checks are separate from the 92 root checks. Use a dedicated checkout at the exact pinned revision.

```sh
git clone https://github.com/SanskarX10/palomar-erdos151.git .scratch/palomar
git -C .scratch/palomar checkout --detach 71e8ad9a24d8239e4a28acc28155cf387be6a9dd
bash problem151/order50/replay_external.sh .scratch/palomar
```

The script checks the upstream pin, reproduces the witnesses, builds the upstream proof modules and runs [VerifyExternal.lean](order50/VerifyExternal.lean) through the adapter. Every external report must use only the same permitted standard axioms. [SOURCES.md](order50/SOURCES.md) records attribution and prior replay details. The new coupling and exterior identities do not depend on this adapter.

## Historical order-41 certificates

Use [papers/151/REPRODUCE.md](../papers/151/REPRODUCE.md) and [verify_order41.sh](verify_order41.sh) for the preserved 92-profile package. This is a separate historical certificate domain. It must not be confused with the count of axiom-audited declarations.

## Documentation replay on 2026-12-12

The root build and root axiom audit both exited 0. Parsing the audit output confirmed 92 unique names in exactly the order requested by `Verify.lean`, with no dependencies outside the allowed set. All computational commands in the deterministic-controls and current-profile sections above completed within their individual 60-second limits and reproduced the listed counts. The separate external Palomar build was not repeated during this documentation pass; its seven-check result is the recorded checkpoint verification.

All relative file links in the five updated landing and verification pages resolve. No Lean sources, theorem statements, audit imports, dependency pins or historical certificates changed in this documentation update.
