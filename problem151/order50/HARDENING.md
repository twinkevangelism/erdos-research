# Verification plan, checkpoint c2d29c1

Use the pinned problem and the existing IsFree on Fin n. Check the two identities by finite maxima and minimum hitting sets. Keep real-analytic inputs separate from graph proofs. Inspect each new theorem from Verify.lean and rerun the prior 300 hosts at seed 151, with the same variable draw order, independently checking mixed edges and every restricted exterior for the core formula. Include both splits of a triangle as negative controls for arbitrary partitions. For the coefficient use rational log bounds on the stationary equation and a sign-changing bracket. Deterministic single-process scripts, 60 seconds each. Check the unmodified dependency pins and retain pre-existing checkout changes.

## Exact partition hypothesis

Let J contain every vertex belonging to any triangle, and T be the induced graph on the remaining vertices. Equality with the triangle core is optional. For each x in J write I_x = N(x) ∩ V(T). The following three conditions together are equivalent to that hypothesis.

1. T is triangle-free.
2. Each I_x is independent in T.
3. If x and y are adjacent in J, then I_x and I_y are disjoint.

Indeed these exclude all triangles using three, two and one exterior vertices respectively. In particular, an edge uv of T with a common neighbor x of the core puts **both** u and v in the triangle core, a contradiction. Conversely a failure of any condition directly exhibits such a triangle. Every edge incident to T is therefore a globally maximal two-clique. A core clique of size at least two cannot extend outside the core, since that would put the extending vertex in a triangle. For S in J and A in T their union is free precisely when S is free relative to J, A is independent, and A avoids every I_x for x in S. Maximization gives the identity in [COUPLING](COUPLING.md). No pair penalty is needed.

If one assumes only that T is triangle-free, take the triangle K₃ with either one or two vertices in J. Its free number is two. The proposed separated maximum gives just one for either split. The script exercises both counterexamples to the weaker hypothesis.

## Exact coefficient and uniformity

For binary entropy h₂ in bits, put A = max h₂(u)/√u over 0 < u ≤ 1. There is an exact implicit specification, without needing an elementary closed form for the optimizer. Write u₀ for the unique interior solution of

    (1+u) ln(1−u) = u ln u,  equivalently (1−u)^(1+u) = u^u.

The derivative of h₂(u)/√u has the sign of the left side minus the right side of the log equation. That difference tends to zero at 0, is positive just to its right, and tends to minus infinity at 1. Its derivative ln((1−u)/u)−2/(1−u) decreases strictly from positive infinity to negative infinity. This proves uniqueness and maximality, since the ratio also tends to zero at either endpoint. At u₀, substitution yields h₂(u₀) = −2 ln(1−u₀)/ln 2. Thus the exact leading coefficient in this entropy argument is

    c* = 2/A = −√u₀ ln 2 / ln(1−u₀).
    0.24148514180881117355 < u₀ < 0.24148514180881117356
    1.232377608938216418 < c* < 1.232377608938216419

These enclosures follow by [rational interval calculation](entropy_interval.py). For z = (x−1)/(x+1) the first m odd powers of the atanh series give ln x with absolute error at most 2|z|^(2m+1)/((2m+1)(1−z²)). The checker uses m = 80, exact rational endpoint signs, integer square root and outward bounds. The rounded 1.23238 is larger than the constant, so use the exact expression or a strict lower truncation as a bound.

Only the **sampled unordered anchor pair** is uniform. Its image is uniform on the distinct signatures by injection. Each slot indicator has its own marginal p = t(t−1)/(q(q−1)), irrespective of the other slots. The entropy chain rule and conditioning reducing entropy give subadditivity without independence or identical distributions. Slots with t < 2 have no cost or entropy. For q ≥ 4 the ratio q h₂(p)/(t−1) is bounded simultaneously for every slot by the larger of

    A √(q/(q−1)) √(√q/(√q−1)),
    √q/(q−1) log₂(e q(q−1)/2).

The first bound applies for t ≥ √q by definition of A. For 2 ≤ t < √q use h₂(p) ≤ p log₂(e/p), p ≥ 2/(q(q−1)) and qt(t−1)/(q(q−1)(t−1)) = t/(q−1). The maximum tends to A. Summing the uniform inequality costs a multiplicative factor on M, regardless of how many exterior vertices there are. Since log₂ binom(q,2)/log₂ q tends to two, every fixed positive c < c* works eventually with a threshold independent of the host and trace list. This argument does not establish sharpness of c* across realizable graphs.

## Consequences for low exterior degree

For a core-free choice S (free relative to J), let U be the union of its exterior neighborhoods, m = |T|, u = |U|, r = m−u, and d_R the average degree of R = T−U. The average includes isolated vertices. Use zero for the empty graph. [Shearer's 1983 theorem](https://www.sciencedirect.com/science/article/pii/0012365X8390273X) gives the finite bound

    β(G) ≥ |S| + ⌈r f(d_R)⌉,       f(d) = (d ln d − d + 1)/(d−1)².

Use f(0) = 1, f(1) = 1/2. The expression ln(d)/d is an asymptotic equivalent at infinity and is insufficient as an exact statement of the theorem. Integrating (1−x)/(1+(d−1)x) from zero to one gives f(d), hence it is decreasing. Each of these consequences holds simultaneously for every S.

* With maximum degree at most D in T, use d_R ≤ D to get β ≥ |S| + ⌈r f(D)⌉.
* With average degree at most D in T, the residual can have higher average. For r > 0 use d_R ≤ mD/r. A second estimate follows by losing at most u members of an independent set of T. Thus β ≥ |S| + max(⌈r f(mD/r)⌉, ⌈m f(D)⌉−u). If r = 0 the lower bound is |S|.
* In either case S empty gives m ≤ b/f(D) when β ≤ b. For example D = 2 gives m ≤ b/(2 ln 2−1), about 2.589b. The conclusion constrains the exterior alone. A graph entirely covered by triangles has m = 0.

There is also a scaling consequence. In a sequence of failures at n = R(3,b+1), if m ≥ λn for fixed 0 < λ ≤ 1, then the **average exterior degree is at least (λ/3−o(1))b**. Indeed [Campos, Jenssen, Michelen and Sahasrabudhe](https://arxiv.org/abs/2505.13371) give n ≥ (1/3−o(1))b²/ln b. For any fixed 0 < c < λ/3, average degree at most cb would give β ≥ m f(cb) ≥ (λ/(3c)−o(1))b > b. In particular bounded average degree forces m = O(b) and the triangle core contains all but a vanishing fraction of the vertices at large jumps. This does not settle the case of a large triangle core.

## Formalization boundary

All graph theorems below use the existing ambient maximal clique predicate on Fin n and the Erdos151 namespace.

* [Coupling.lean](../Coupling.lean) defines beta by finite maximization. beta_eq_compl_transversal connects it to the pinned objective. Hits is a hitting set of all nonempty traces on D for cliques contained in D ∪ W. With D = Q or F these are exactly the two costs of COUPLING.md. global_coupling assumes only disjointness and anticompleteness of Q and Z. zeroFibre_coupling supplies the canonical Z without additional assumptions.
* [Exterior.lean](../Exterior.lean) defines BigIn by maximality among subsets of J using the original labels. CoversTriangles.bigIn_iff proves equivalence with ambient maximality for those cliques. CoversTriangles.split establishes the equivalence for each individual subset, triangle_free_exterior proves the maximum formula, and canonical_exterior instantiates it on every graph with no additional premises. CoversTriangles.alpha_le_beta includes the empty-core-choice bound.
* [AnalyticInputs.lean](../AnalyticInputs.lean) defines the optimizer condition, uniform trace bound and pair-count growth. aggregate_trace_bits and entropy_threshold prove the summation and asymptotic threshold conversion given those last two estimates and the entropy lower bound for the given trace list. A is a positive parameter, with the application A = entropyRatio u₀ justified in writing. beta_of_shearer transfers a residual estimate to the graph. Entropy subadditivity and separation, optimization, uniform estimates, the decimal certificate, Shearer's bound, the Ramsey input and the scaling consequence remain outside the Lean proofs. The interfaces introduce no axioms.

## Replay from the repository root

    lake build
    lake env lean Verify.lean
    timeout 60 python3 problem151/order50/entropy_interval.py
    timeout 60 python3 problem151/order50/coupling_controls.py 12
    timeout 60 python3 problem151/order50/coupling_controls.py 300

Under Python 3.13.5 the pilot completed in 0.13 s and the full replay in 3.92 s. All 300 graphs, 889 cliques, 1,810 caps and 1,132 unsafe edge incidences passed. The added checks tested 86,176 full subset splits and 934 exterior edge incidences, counting both endpoints for an edge inside the exterior. No timeout occurred.

The pinned Lean 4.33.1 root build passed (9,000 jobs). [Verify.lean](../../Verify.lean) reported 89 distinct theorem names, including all 66 prior checks and 23 new checks, each within propext, Classical.choice and Quot.sound. This counts declarations checked for axiom dependencies. The old placeholder warnings in 137.lean and problem963/Parity.lean and the local AGENTS.md modification in the pinned Formal Conjectures checkout predate this work. No new proof placeholders or custom axioms were introduced. The manifest and toolchain are unchanged.

The separate Palomar adapter was rebuilt against the cached upstream modules at 71e8ad9a24d8239e4a28acc28155cf387be6a9dd. All seven VerifyExternal.lean reports passed with the same permitted dependencies. This replays the last two Lean commands in [replay_external.sh](replay_external.sh) without rebuilding upstream Palomar. The new identities are independent of this adapter.
