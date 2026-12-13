# Research status · WOWII active, Erdős archived

**Start with [CURRENT.md](CURRENT.md) and [issue #19](https://github.com/twinkevangelism/erdos-research/issues/19).** The active maintainer project is finding finite graph counterexamples to **WOWII 199 and 189**, with **133** as fallback. Code and evidence live in [counterexamples/](counterexamples/).

## Erdős archive

The maintainer’s [Erdős campaign](HANDOFF.md) is paused. Existing collaborator work on [draft #17](https://github.com/twinkevangelism/erdos-research/pull/17) remains independent.

[Combined review and replays](INTEGRATION.md) · #151 research baseline [`fbee513`](https://github.com/twinkevangelism/erdos-research/commit/fbee513). The original campaign was tracked in [issue #7](https://github.com/twinkevangelism/erdos-research/issues/7) and [PR #8](https://github.com/twinkevangelism/erdos-research/pull/8). Independent review of the written #151 claims is pending.

## Status legend

| Status | Meaning |
| --- | --- |
| ✅ Formal theorem | Proved in Lean 4 and audited through `Verify.lean`. Dependencies are a subset of `propext`, `Classical.choice`, `Quot.sound`, with no `sorry` in the audited proof or its dependencies. |
| 🟡 Computational / Partial | A Lean framework with explicit hypotheses, deterministic computational evidence or certified interval arithmetic. The full accompanying claim is not a Lean theorem. |
| ⬜ Written argument | Complete human-readable proof with stated dependencies. Lean formalisation of the full claim and independent human peer review are pending. |
| 🔴 Open | An unresolved statement or active research frontier. |

## Portfolio

| Problem | Formal and computational results | Open work |
| --- | --- | --- |
| [#137](problem137/README.md) | ✅ `Erdos137.powerful_triple_iff` proves the criterion for exactly three positive consecutive integers. 🟡 C++20 exclusions for triples and [four-term windows](problem137/FOUR.md) through endpoint $2^{64}-1$. Independent trial division checked all 199,998 triples through endpoint 200,000, and a separate calculation checked the full generation count. | 🔴 General lengths, values above the bound and remaining variants. |
| [#151](problem151/README.md) | ✅ Coupling, triangle-free exterior, mixed-clique exclusions and neighborhood extension. 🟡 Entropy interval, witnesses and finite profile filters. ⬜ Written arguments cover $n\le52$, $55\le n\le60$ and $n=66$. | Order 54 has a [proof candidate](problem151/order50/ORDER54.md). 🔴 Three marked profiles and the four-clique-free case remain at 53 under the proposed reduction. Orders 61–65 remain open with $K_5+$ excluded in the $H=13$ branch. Unrestricted conjecture open. |
| [#272 · Arithmetic intersections](problem272/README.md) | ✅ Clique equivalence and structural lemmas. 🟡 Without a common point, exact maxima 79 at 13 and 92 at 14. At 15, the maximum is 106 when a member has size at least ten. | 🔴 [Remaining 15-point cases](problem272/FRONTIER.md) and the general formula. |
| [#864 · Weighted differences](problem864/README.md) | ✅ Weighted interval bound and explicit estimate. 🟡 The stability argument extends the core fraction threshold to 0.59977… under [extra hypotheses](problem864/DIFFERENCES.md). | 🔴 The conjectured leading constant in general. |
| [#963](problem963/README.md) | ✅ `addDissociated_insert_odd` and `no_dissociated_subset_filter_even`. 🟡 [Exact maximum 24](problem963/WINDOW72.md) on $[1,B]$ for $27\le B\le72$. The witness is $\{1,\ldots,21,24,25,27\}$; no size-32 witness exists in this window. | 🔴 General problem and larger windows. Interrupted heuristic runs remain recorded in [sweep.log](problem963/sweep.log). |
| [#1206(ii) · Cubic sums](problem1206/README.md) | ✅ Uniform density criterion and $D(12,51)\le44/51$. 🟡 Starting at 12, the first gap occurs at 51. One set achieves $44/51$ versus $34/39$ with separate optimizers. | 🔴 Existence of a set of positive lower density. |

## #151 results ledger

| Status | Claim | Proof or verification record |
| --- | --- | --- |
| ✅ | Global Coupling Identity, Triangle-Free Exterior Reduction, Mixed-Clique Exclusions and Exterior Neighborhood Extension Theorem. | [Coupling](problem151/Coupling.lean) · [Exterior](problem151/Exterior.lean) · [Neighborhood](problem151/Neighborhood.lean) |
| 🟡 | Strengthened entropy bound $M(Q)\ge(c_*-o(1))q\log_2q$, $c_*\in(1.232377608938216418,1.232377608938216419)$. | [Rigidity proof](problem151/order50/RIGIDITY.md) · [Rational certificate](problem151/order50/entropy_interval.py) |
| 🟡 | Shearer dichotomy, $\Theta(q\log q)$ rigidity families and the single-neighborhood dense-exterior obstruction. | [Analytical scope](problem151/order50/HARDENING.md) · [Neighborhood scope](problem151/order50/NEIGHBOR.md). The constructions are written arguments; their general existence proofs are not Lean theorems. |
| ⬜ | #151 for $n\le52$, exact maximum $n-10$ on 41–46 and $n-11$ on 50–52. | [Main proof](problem151/order50/PROOF.md) · [Sources and witnesses](problem151/order50/SOURCES.md) |
| ⬜ | #151 on 55–60 using the 60-vertex Ramsey witness; #151 at 66 using the generalized Palomar argument. | [Frontier proof](problem151/order50/FRONTIER.md) · [Recurrence](problem151/order50/RECURRENCE.md) |
| ⬜ | Order 54 proof candidate using a bound on residual edges outside the support and a simultaneous deletion in $L(K_5)$. Human review and formalization pending. | [Proof](problem151/order50/ORDER54.md) · [Checks](problem151/order50/check_order54.py) |
| 🔴 | At 53, the archived 260 profiles narrow to 11 by computation and three after the proposed link argument. Orders 61–65 and the unrestricted conjecture remain unresolved. | [Order 53 reduction](problem151/order50/MIXED53.md) · [Earlier counts](problem151/order50/NEIGHBOR.md) |

## Verification at this checkpoint

| Check | Scope and outcome |
| --- | --- |
| `lake build` | Lean 4.33.1, 9,008 jobs, exit 0. Inherited open-statement warnings in #137 and #963 remain. |
| `lake env lean Verify.lean` | 154 distinct declarations across six problems, including 89 for #151. Every dependency is among `propext`, `Classical.choice`, `Quot.sound`. |
| Separate Palomar audit | Seven declarations, using the pinned upstream project and adapter. See [reproduction](problem151/order50/SOURCES.md). |
| #151 definition-level controls | 300 graphs, 889 marked cliques, 1,810 caps, 86,176 splits and 784 neighborhood tests at seed 151. |
| #137 and #963 archive | Independent #137 trial-division and count audits. Fresh #963 C++ parity and exhaustive audits reproduced 24; direct subset-sum checks confirmed all 134,596 witness six-subsets. |

[Verification commands and limitations](problem151/VERIFICATION.md) distinguish formal theorems, conditional analytical interfaces, deterministic tests and written proofs. A successful build does not certify the unrestricted conjectures or every accompanying computational claim. Preserve the archived upstream placeholders under [AGENTS.md](AGENTS.md).

## Research navigation

[Current #151 report](problem151/README.md) · [Campaign index](problem151/order50/README.md) · [Historical order-41 review](papers/151/README.md) · [#137 report](problem137/README.md) · [#963 report](problem963/README.md)

## Sources and local archives

| Existing directory under `~/projects/` | Contents and role |
| --- | --- |
| `erdos137-verified` | Shared base. The original #137 paper trail comprises `137.lean`, the report, three C++ files, the independent Python checker and the recorded full run. The archive baseline is commit `83bd42993437150d7aac9258faecb5f7895c0cef`. |
| `erdos963-verified` | Standalone #963 archive at `e332d8dc668f97c5f754430cc8059fe021c79b32`. The research record includes the report, plan, three C++ sources and four recorded logs, shared under `problem963/`. The archive also holds three compiled Linux executables. Its `963.lean` snapshot matches the upstream base and predates the parity lemmas. |
| `erdos137_artifact` | Earlier #137 work directory. Contains `TripleScratch.lean`, `TripleTest.lean`, `TripleAxioms.lean`, three Linux executables and byte-identical copies of the #137 search sources, checker and full-run log. |
| `formal-conjectures` | Full Lean 4 development checkout and upstream integration point. Its local `AGENTS.md` records the original planning, search and Lean verification workflow. The problem branches carry the #137 proof at `4679d6b9` and the #963 parity proof at `8fbf5239d98ac6a3be6b8ffbc1447b868fdc3bd8`. Both have locally recorded remote-tracking refs. |

`137.lean` and `problem963/Parity.lean` retain the Formal Conjectures copyright
headers. The #963 file is the exact source from the parity proof branch. The
[Apache 2.0 license](licenses/Apache-2.0.txt) accompanies those files. The Lean
dependency pins the [upstream Formal Conjectures base](https://github.com/google-deepmind/formal-conjectures/commit/f606af160664c5a10952e9a957b100a1cd45bbeb).
