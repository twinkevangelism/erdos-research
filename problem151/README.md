# Erdős #151 — Clique transversals

✅ Structural identities in Lean 4 · 🟡 Computational and analytical progress · ⬜ Written finite-order proofs · 🔴 Unrestricted conjecture open

[Integrated corrections and replay](../INTEGRATION.md) · Research baseline [`fbee513`](https://github.com/twinkevangelism/erdos-research/commit/fbee513). **Written proofs cover every order through 52, orders 55–60, and order 66. Independent human review of these combined arguments is pending.** A [new proof candidate at 54](order50/ORDER54.md) is ready for review.

[Original problem](https://www.erdosproblems.com/151) · [Tracking issue #7](https://github.com/twinkevangelism/erdos-research/issues/7) · [PR #8](https://github.com/twinkevangelism/erdos-research/pull/8) · [Reproduce](VERIFICATION.md) · [Campaign index](order50/README.md)

## Statement and conventions

For a graph $G$ on $n$ vertices let $\tau(G)$ be the minimum number of vertices meeting every globally inclusion-maximal clique of size at least two. A free set contains no such clique, and its maximum size is $\beta(G)=n-\tau(G)$. Let $H(n)$ be the minimum independence number among triangle-free graphs on $n$ vertices. Erdős #151 asks whether $\beta(G)\ge H(n)$ always holds.

A marked clique's zero fibre $Z$ and the triangle-free exterior $T$ are different sets. The latter consists of vertices outside the triangle core. The [mixed-clique audit](order50/HARDENING.md) explains why every edge touching $T$ is globally maximal.

## Status legend

| Status | Meaning |
| --- | --- |
| ✅ Formal theorem | Lean 4 proof audited by `Verify.lean`, with no `sorry` dependency and only permitted standard axioms. |
| 🟡 Computational / Partial | Deterministic evidence, interval arithmetic or a Lean theorem with explicit analytical hypotheses. |
| ⬜ Written argument | Complete proof in prose. Full Lean formalisation and independent human review are pending. |
| 🔴 Open | An unresolved case or research frontier. |

## Results ledger

| Status | Result | Evidence and limits |
| --- | --- | --- |
| ✅ | Global Coupling Identity. | [Coupling.lean](Coupling.lean), `Erdos151.global_coupling` and `zeroFibre_coupling`. One hitting cost uses each shared zero once. |
| ✅ | Triangle-Free Exterior Reduction and Mixed-Clique Exclusions. | [Exterior.lean](Exterior.lean), `triangle_free_exterior`, `canonical_exterior` and `CoversTriangles.split`. The core contains every triangle vertex. |
| ✅ | Exterior Neighborhood Extension Theorem. | [Neighborhood.lean](Neighborhood.lean), `CoversTriangles.neighborhood_gain`, `high_degree_gain`, `neighborhood_exclusion`. Exclusion requires a score strictly above the obstruction cap. |
| ✅ | Structural, deletion, incidence and arithmetic reductions. | [Exact declaration inventory](../Verify.lean). **154 repository-wide audits, including 89 for #151**; pinned build of 9,008 jobs. |
| 🟡 | $M(Q)\ge(c_*-o(1))q\log_2q$, with $c_*\in(1.232377608938216418,1.232377608938216419)$. | [Proof](order50/RIGIDITY.md) · [Exact rational certificate](order50/entropy_interval.py). [AnalyticInputs.lean](AnalyticInputs.lean) proves conditional aggregation and threshold conversion. |
| 🟡 | Shearer dichotomy for the exterior. | [Degree bounds and hypotheses](order50/HARDENING.md). The classical independence and Ramsey estimates remain external inputs. |
| 🟡 | $\Theta(q\log q)$ rigidity constructions and the single-neighborhood dense-exterior obstruction. | [Constructions](order50/RIGIDITY.md) · [Neighborhood limitation](order50/NEIGHBOR.md). General constructions are written proofs. These expose barriers to the methods and do not refute #151. |
| ⬜ | #151 for every $n\le52$. | [Safe-deletion proof](order50/PROOF.md) · [Published inputs and attribution](order50/SOURCES.md). Exact maxima below. |
| ⬜ | Proposed proof at 54, yielding a sharp maximum of $54-H(54)$ without evaluating $H(54)$. | [Proof](order50/ORDER54.md) · [Residual edge bound](order50/MIXED_COST.md) · [Six-pair case](order50/PRISM.md) |
| ⬜ | #151 at orders 55–60. | [Extension](order50/NEXT.md) · [60-vertex Ramsey witness and interval](order50/FRONTIER.md). The value $H(n)=12$ is a conditional regime, not an unbounded plateau. |
| ⬜ | #151 at order 66. | [Generalized Palomar star-and-square argument](order50/RECURRENCE.md). |

The formal labels apply to the listed declarations. The complete finite-order theorems combine written mathematics, computational checks and external results. None is presented as a fully formalized resolution of the original conjecture.

## Exact finite maxima

| Orders | Maximum $\tau(G)$ among graphs of that order | Status and witness |
| --- | --- | --- |
| $41\le n\le46$ | $n-10$ | ⬜ [Proof and pinned 46-vertex witness](order50/PROOF.md). At 41 this is 31. |
| $50\le n\le52$ | $n-11$ | ⬜ [Proof and pinned 52-vertex witness](order50/PROOF.md). At 50 this is 39. |
| $59\le n\le60$ | $n-12$ | ⬜ [Ramsey upper bound and checked 60-vertex witness](order50/FRONTIER.md). |

## Remaining frontier

| Order or scope | Remaining obligation at `fbee513` | Evidence |
| --- | --- | --- |
| 53 | The archived **260** profiles reduce to **11** by projection and **3** (11 labels) under the proposed link argument. The four-clique-free exception remains a separate obligation. | [Argument](order50/MIXED53.md) · [Projection](order50/mixed53.txt) · [Archive](order50/compatible53.txt) |
| 54 | The archived filters leave **3** profiles representing 11 labels. The [proof candidate](order50/ORDER54.md) addresses all three independently of the census. | [Joint budget and proof](order50/NEIGHBOR.md) · [pair_budget.py](order50/pair_budget.py) |
| 61–65 | Four-clique and four-clique-free cases remain in the $H=13$ branch. $K_5$ and larger obstructions are excluded in that branch. | [Five-clique argument](order50/NEIGHBOR.md#five-clique-exclusion-at-6165) |
| All orders | Unrestricted #151, including the dense-exterior and dominant-core regimes. | [Coupled core formulation](order50/COUPLING.md) |

The three profiles in the archived order-54 calculation are indexed by $(W,z,d_0d_1d_2d_3)$, where $W$ is repeated exterior incidence, $z$ is zero-fibre size and $d_i=8-|B_i|$ is the support deficit.

| Profile | Shared trace masks | Labelled multiplicity |
| --- | --- | --- |
| $(6,24,0000)$ | `3569ac` | 1 |
| $(6,25,0001)$ | `3569ac` | 4 |
| $(7,25,0000)$ | `33569ac` | 6 |

A surviving profile satisfies the stated necessary filters. Existence of a corresponding graph has not been established. The marked-four-clique census does not cover the four-clique-free case.

## Reproduce and review

From the repository root run the pinned Lean checks and the current finite controls.

```sh
lake build
lake env lean Verify.lean
python3 problem151/order50/entropy_interval.py
python3 problem151/order50/coupling_controls.py 300
python3 problem151/order50/compatible.py 54 53
python3 problem151/order50/pair_budget.py
python3 -BOO problem151/order50/check_order54.py
python3 -B problem151/order50/mixed53.py 53
python3 -BOO problem151/order50/check_pairs53.py
python3 problem151/order50/five_jump.py 10
```

The [verification guide](VERIFICATION.md) records expected counts, warning provenance and the separate external proof replay. The root build has inherited placeholder warnings in #137 and #963, while the audited proofs use only `propext`, `Classical.choice`, `Quot.sound`. No new placeholders are permitted by [AGENTS.md](../AGENTS.md).

## Earlier order-41 package

The [manuscript](../papers/151/order41.tex), [review brief](../papers/151/REVIEW.md), [audit](AUDIT.md) and [reproduction instructions](../papers/151/REPRODUCE.md) preserve the original 92-profile proof and certificates. Its **92 incidence profiles** are a historical search domain, distinct from the current **154 Lean declaration audits**.

| Historical component | Record |
| --- | --- |
| Search formulation and calibration | [PLAN.md](PLAN.md) · [RESULTS.md](RESULTS.md) |
| Structural reductions | [OMEGA4.md](OMEGA4.md) · [REDUCTIONS.md](REDUCTIONS.md) |
| Five-clique proof | [CLIQUE5.md](CLIQUE5.md) |
| Marked-four-clique certificates | [CLIQUE4.md](CLIQUE4.md) · [SHARED_RESIDUALS.md](SHARED_RESIDUALS.md) |
| Residual refinements | [EIGHTEEN.md](EIGHTEEN.md) · [SIXTEEN.md](SIXTEEN.md) · [FOURTEEN.md](FOURTEEN.md) · [WEDGES.md](WEDGES.md) · [EXCLUSIVE.md](EXCLUSIVE.md) |

Original coordination remains in [issue #3](https://github.com/twinkevangelism/erdos-research/issues/3) and [PR #6](https://github.com/twinkevangelism/erdos-research/pull/6). The current campaign is in issue #7 and draft PR #8. External results and contributors, including SanskarX10 and the Palomar contributors, are credited in [SOURCES.md](order50/SOURCES.md) and the [historical review](../papers/151/REVIEW.md).
