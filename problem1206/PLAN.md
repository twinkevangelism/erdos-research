# Plan and scope · 12 December 2026

This plan concerns simultaneous prefixes for Erdős problem 1206(ii).
The repository base is `099e6a40bb820ece1d9f9a7479789a630da315cb`.
The pinned target is `Erdos1206.erdos_1206.parts.ii` at Formal Conjectures
`f606af160664c5a10952e9a957b100a1cd45bbeb`. The two upstream questions are not inputs.

1. For positive integers M ≤ N and A ⊆ [1,N], require injectivity of
   (x,y) ↦ x³+y³ for x ≤ y in A. Maximize the minimum of |A ∩ [1,m]|/m over
   M ≤ m ≤ N. Compare with the minimum of the *separate* optima. Test for a strict
   gap. No inference of uniform positivity from finitely many endpoints.
2. Prove the fixed-M, fixed-rational-d > 0 uniform criterion via compatible
   prefixes. Reconcile [0,b), deletion of zero and infinitude. Seek a fixed start
   and quantitative refinements. Check relevant prior work and priority limits.
3. First pass ≤ 900 s wall time, single-thread deterministic search per job.
   Rank within the assigned topic by information per cost. First do 12,16,32,64
   at M=12, then 128,256, then localize a separation if tractable. Enumerate
   collision supports from all pairs including repeats. Order thresholds by
   exact fractions k/m. Prove feasibility by a witness at the optimum and
   refute the next higher threshold by exhaustive branching on an unhit edge,
   closing subtrees only by proved prefix-budget contradictions. Pivot to a
   different replayable bound or report intervals if the tree grows too large.
4. Predict controls independently before comparing. Check 1729, diagonal
   handling, and all M ≤ N ≤ 16 by a definition-based oracle. Require independent
   integer replay of lower and upper certificates, including negative tests
   under Python -O. Record full coverage and interruptions. Silence is inconclusive.
5. Formalize reductions as feasible under the pins. Build and audit each claimed
   declaration including nested names. Separate any unverified proof, external
   claim, exploratory run and checked certificate. Record the results in
   [VERIFICATION.md](VERIFICATION.md).
