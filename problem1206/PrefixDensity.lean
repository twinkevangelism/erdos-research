module

public import FormalConjecturesForMathlib.Combinatorics.Basic
public import FormalConjecturesForMathlib.Data.Set.Density
public import Mathlib.Order.Filter.Ultrafilter.Defs
public import Mathlib.Topology.Order.LiminfLimsup

/-!
# Simultaneous prefix bounds for Erdős problem 1206(ii)

`D M N` optimizes **one** admissible set over all cutoffs from `M` through `N`.
The optimizer may depend on `N`. The ultrafilter argument below extracts a single
set realizing all the bounds when the start and threshold are fixed.

The left side of `part_ii_iff_uniform_D` is the proposition from
`Erdos1206.erdos_1206.parts.ii` in the pinned Formal Conjectures revision.
Neither open question is used.
-/

@[expose] public section

namespace Erdos1206

open Filter

/-- Proportion of positive indices through `m` belonging to `A`. -/
noncomputable def prefixRatio (A : Set ℕ) (m : ℕ) : ℚ :=
  ((A ∩ Set.Icc 1 m).ncard : ℚ) / m

/-- Finite candidate sets of indices. The Sidon test includes repeated summands. -/
noncomputable def candidates (N : ℕ) : Finset (Finset ℕ) :=
  open scoped Classical in
  (Finset.Icc 1 N).powerset.filter fun S =>
    IsSidon ((fun n : ℕ => n ^ 3) '' (S : Set ℕ))

theorem candidates_nonempty (N : ℕ) : (candidates N).Nonempty := by
  refine ⟨∅, ?_⟩
  simp [candidates, IsSidon]

/-- Maximum over admissible subsets of `[1,N]` of the minimum prefix ratio
on `[M,N]`. The unused case `N < M` has value zero. -/
noncomputable def D (M N : ℕ) : ℚ :=
  if h : M ≤ N then
    (candidates N).sup' (candidates_nonempty N) fun S =>
      (Finset.Icc M N).inf' (Finset.nonempty_Icc.mpr h) (prefixRatio (S : Set ℕ))
  else 0

/-- Interpret the max-min inequality as an attained finite threshold. -/
theorem le_D_iff {M N : ℕ} (h : M ≤ N) (d : ℚ) :
    d ≤ D M N ↔ ∃ S : Finset ℕ, S ⊆ Finset.Icc 1 N ∧
      IsSidon ((fun a : ℕ => a ^ 3) '' (S : Set ℕ)) ∧
      ∀ m, M ≤ m → m ≤ N → d ≤ prefixRatio S m := by
  simp only [D, dif_pos h, Finset.le_sup'_iff, candidates, Finset.mem_filter,
    Finset.mem_powerset, and_assoc]
  refine exists_congr fun S => and_congr_right' (and_congr_right' ?_)
  exact (Finset.le_inf'_iff (Finset.nonempty_Icc.mpr h) (prefixRatio (S : Set ℕ))).trans
    (by simp only [Finset.mem_Icc, and_imp])

/-- Restrict an admissible set to the search window without changing earlier ratios. -/
theorem le_D_of_prefixes {M N : ℕ} {d : ℚ} {A : Set ℕ} (h : M ≤ N)
    (hs : IsSidon ((fun a : ℕ => a ^ 3) '' A))
    (hr : ∀ m, M ≤ m → m ≤ N → d ≤ prefixRatio A m) : d ≤ D M N := by
  let hfin := (Set.finite_Icc 1 N).inter_of_right A
  refine (le_D_iff h d).mpr ⟨hfin.toFinset, ?_, ?_, ?_⟩
  · intro x hx
    exact Finset.mem_Icc.mpr (hfin.mem_toFinset.mp hx).2
  · rw [Set.Finite.coe_toFinset]
    exact Set.IsSidon.subset hs (Set.image_mono Set.inter_subset_left)
  · intro m hm hn
    have hsub : Set.Icc 1 m ⊆ Set.Icc 1 N := Set.Icc_subset_Icc le_rfl hn
    rw [Set.Finite.coe_toFinset, prefixRatio, Set.inter_assoc,
      Set.inter_eq_self_of_subset_right hsub]
    exact hr m hm hn

/-- Enlarging the endpoint while keeping the start fixed cannot improve the optimum. -/
theorem D_antitone {M N K : ℕ} (h : M ≤ N) (hk : N ≤ K) : D M K ≤ D M N := by
  obtain ⟨S, _, hs, hr⟩ := (le_D_iff (h.trans hk) (D M K)).mp le_rfl
  exact le_D_of_prefixes h hs fun m hm hn => hr m hm (hn.trans hk)

/-- Any sequence of finite witnesses has a set agreeing with arbitrarily late
witnesses on each finite test set. No compatibility of adjacent witnesses is required. -/
theorem finite_agreement (S : ℕ → Finset ℕ) :
    ∃ A : Set ℕ, ∀ T : Set ℕ, T.Finite → ∀ m : ℕ,
      ∃ n ≥ m, ∀ x ∈ T, (x ∈ A ↔ x ∈ S n) := by
  obtain ⟨u, hu⟩ := Ultrafilter.exists_le (atTop : Filter ℕ)
  let A := {x : ℕ | ∀ᶠ n in u, x ∈ S n}
  refine ⟨A, ?_⟩
  intro T hT m
  have ha : ∀ᶠ n in u, ∀ x ∈ T, (x ∈ A ↔ x ∈ S n) := by
    refine hT.eventually_all.mpr ?_
    intro x _
    by_cases hx : x ∈ A
    · have h₁ : ∀ᶠ n in u, x ∈ S n := hx
      exact h₁.mono fun _ hn => iff_of_true hx hn
    · have h₂ : ∀ᶠ n in u, x ∉ S n := Ultrafilter.eventually_not.mpr hx
      exact h₂.mono fun _ hn => iff_of_false hx hn
  exact (((eventually_ge_atTop m).filter_mono hu).and ha).exists

/-- Exact compactness at a fixed threshold. A Sidon violation has at most
four indices, and each ratio depends only on one finite prefix. -/
theorem all_le_D_iff (M : ℕ) (d : ℚ) :
    (∀ N ≥ M, d ≤ D M N) ↔
      ∃ A : Set ℕ, 0 ∉ A ∧ IsSidon ((fun a : ℕ => a ^ 3) '' A) ∧
        ∀ m ≥ M, d ≤ prefixRatio A m := by
  constructor
  · intro h
    choose S hsub hs hr using fun n =>
      (le_D_iff (le_max_left M n) d).mp (h _ (le_max_left _ _))
    obtain ⟨A, ha⟩ := finite_agreement S
    refine ⟨A, ?_, ?_, ?_⟩
    · intro h₀
      obtain ⟨n, _, hn⟩ := ha {0} (Set.finite_singleton 0) 0
      have := (Finset.mem_Icc.mp (hsub n ((hn 0 rfl).mp h₀))).1
      omega
    · rintro _ ⟨a, ha₁, rfl⟩ _ ⟨b, hb, rfl⟩ _ ⟨c, hc, rfl⟩ _ ⟨e, he, rfl⟩ hsum
      obtain ⟨n, _, hn⟩ := ha {a, b, c, e} (by simp) 0
      exact hs n _ ⟨a, (hn a (by simp)).mp ha₁, rfl⟩
        _ ⟨b, (hn b (by simp)).mp hb, rfl⟩ _ ⟨c, (hn c (by simp)).mp hc, rfl⟩
        _ ⟨e, (hn e (by simp)).mp he, rfl⟩ hsum
    · intro m hm
      obtain ⟨n, hmn, hn⟩ := ha _ (Set.finite_Icc 1 m) m
      have heq : A ∩ Set.Icc 1 m = (S n : Set ℕ) ∩ Set.Icc 1 m := by
        ext x
        exact and_congr_left (hn x)
      rw [prefixRatio, heq]
      exact hr n m hm (hmn.trans (le_max_right _ _))
  · rintro ⟨A, _, hs, hr⟩ N hN
    exact le_D_of_prefixes hN hs fun m hm _ => hr m hm

/-- `Set.partialDensity` uses `[0,n)`. Replacing this by `[1,n]` changes
the count by at most one, regardless of which endpoints belong to the set. -/
theorem prefixRatio_bounds (A : Set ℕ) (n : ℕ) :
    A.partialDensity Set.univ n ≤ (prefixRatio A n : ℝ) + 1 / n ∧
    (prefixRatio A n : ℝ) ≤ A.partialDensity Set.univ n + 1 / n := by
  have hl : A ∩ Set.Iio n ⊆ insert 0 (A ∩ Set.Icc 1 n) := by
    rintro x ⟨hx, hxn⟩
    by_cases h : x = 0
    · exact Or.inl h
    · exact Or.inr ⟨hx, Nat.one_le_iff_ne_zero.mpr h, (Set.mem_Iio.mp hxn).le⟩
  have hr : A ∩ Set.Icc 1 n ⊆ insert n (A ∩ Set.Iio n) := by
    rintro x ⟨hx, _, hxn⟩
    rcases hxn.eq_or_lt with h | h
    · exact Or.inl h
    · exact Or.inr ⟨hx, h⟩
  simp only [Set.partialDensity, Set.inter_univ, Set.univ_inter, Nat.ncard_Iio,
    prefixRatio, Rat.cast_div, Rat.cast_natCast, ← add_div]
  constructor
  · apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg n)
    exact_mod_cast (Set.ncard_le_ncard hl).trans (Set.ncard_insert_le _ _)
  · apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg n)
    exact_mod_cast (Set.ncard_le_ncard hr).trans (Set.ncard_insert_le _ _)

/-- Any rational strictly below the lower density is eventually a prefix bound. -/
theorem eventually_le_prefixRatio {A : Set ℕ} {d : ℚ} (h : (d : ℝ) < A.lowerDensity) :
    ∀ᶠ n in atTop, d ≤ prefixRatio A n := by
  obtain ⟨e, hde, he⟩ := exists_between h
  have hev : ∀ᶠ n in atTop, e < A.partialDensity Set.univ n := by
    refine eventually_lt_of_lt_liminf he ?_
    exact ⟨0, eventually_map.mpr (Eventually.of_forall fun _ => by
      simp only [Set.partialDensity]
      positivity)⟩
  filter_upwards [hev, tendsto_one_div_atTop_nhds_zero_nat.eventually
    (gt_mem_nhds (sub_pos.mpr hde))] with n hen hn
  change 1 / (n : ℝ) < e - d at hn
  have : (d : ℝ) ≤ prefixRatio A n := by linarith [(prefixRatio_bounds A n).1]
  exact_mod_cast this

/-- Eventual prefix bounds pass to the lower density without loss. -/
theorem le_lowerDensity_of_prefixRatio {A : Set ℕ} {d : ℚ}
    (h : ∀ᶠ n in atTop, d ≤ prefixRatio A n) : (d : ℝ) ≤ A.lowerDensity := by
  by_contra! hlt
  obtain ⟨e, he, hed⟩ := exists_between hlt
  have hev : ∀ᶠ n in atTop, e ≤ A.partialDensity Set.univ n := by
    filter_upwards [h, tendsto_one_div_atTop_nhds_zero_nat.eventually
      (gt_mem_nhds (sub_pos.mpr hed))] with n hn hsmall
    change 1 / (n : ℝ) < d - e at hsmall
    have hcast : (d : ℝ) ≤ prefixRatio A n := by exact_mod_cast hn
    linarith [(prefixRatio_bounds A n).2]
  apply he.not_ge
  rw [Set.lowerDensity, liminf_eq]
  refine le_csSup ?_ hev
  refine ⟨1, ?_⟩
  intro x hx
  obtain ⟨n, hn⟩ := (show ∀ᶠ n in atTop, x ≤ A.partialDensity Set.univ n from hx).exists
  exact hn.trans (A.partialDensity_le_one Set.univ n)

/-- Equivalence with the exact upstream existential statement, preserving its
infinitude requirement and the order of the finite quantifiers. -/
theorem part_ii_iff_uniform_D :
    (∃ A : Set ℕ, A.Infinite ∧ 0 < A.lowerDensity ∧
      IsSidon ((fun a : ℕ => a ^ 3) '' A)) ↔
    ∃ M : ℕ, 1 ≤ M ∧ ∃ d : ℚ, 0 < d ∧ ∀ N ≥ M, d ≤ D M N := by
  constructor
  · rintro ⟨A, _, hd, hs⟩
    obtain ⟨d, hpos, hlt⟩ := exists_rat_btwn hd
    obtain ⟨M, hM⟩ := eventually_atTop.1 (eventually_le_prefixRatio hlt)
    refine ⟨max 1 M, le_max_left _ _, d, by exact_mod_cast hpos, ?_⟩
    intro N hN
    exact le_D_of_prefixes hN hs fun m hm _ => hM m ((le_max_right _ _).trans hm)
  · rintro ⟨M, _, d, hd, h⟩
    obtain ⟨A, _, hs, hr⟩ := (all_le_D_iff M d).mp h
    have hpos : 0 < A.lowerDensity := lt_of_lt_of_le (by exact_mod_cast hd)
      (le_lowerDensity_of_prefixRatio (eventually_atTop.2 ⟨M, hr⟩))
    refine ⟨A, ?_, hpos, hs⟩
    intro hfin
    have hzero : A.lowerDensity = 0 := (Nat.hasDensity_zero_of_finite hfin).liminf_eq
    exact hpos.ne' hzero

/-- Doubling the indices and adjoining 1 preserves the cube Sidon condition.
In the cube image the old elements are multiples of 8. The sum types with
zero, one or two new summands have distinct residues modulo 8. -/
theorem sidon_double_insert {A : Set ℕ} (hs : IsSidon ((fun n : ℕ => n ^ 3) '' A)) :
    IsSidon ((fun n : ℕ => n ^ 3) '' insert 1 ((fun n : ℕ => 2 * n) '' A)) := by
  let C := (fun n : ℕ => 8 * n) '' ((fun n : ℕ => n ^ 3) '' A)
  have hc : IsSidon C := by
    rintro _ ⟨a, ha, rfl⟩ _ ⟨b, hb, rfl⟩ _ ⟨c, hc, rfl⟩ _ ⟨e, he, rfl⟩ hsum
    change 8 * a + 8 * c = 8 * b + 8 * e at hsum
    rcases hs a ha b hb c hc e he (by omega) with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> simp
  have heq : (fun n : ℕ => n ^ 3) '' insert 1 ((fun n : ℕ => 2 * n) '' A) =
      C ∪ {1} := by
    rw [Set.image_insert_eq, Set.union_singleton]
    simp only [C, Set.image_image, mul_pow, one_pow, show (2 : ℕ) ^ 3 = 8 by rfl]
  rw [heq]
  apply (Set.IsSidon.insert hc).mpr
  right
  rintro _ ⟨a, _, rfl⟩ _ ⟨b, _, rfl⟩
  refine ⟨?_, ?_⟩
  · change 1 + 1 ≠ 8 * a + 8 * b
    omega
  · rintro _ ⟨c, _, rfl⟩
    change 1 + 8 * a ≠ 8 * b + 8 * c
    omega

/-- Prefix count of the doubled set with 1 adjoined. -/
theorem ncard_double_insert (A : Set ℕ) {m : ℕ} (hm : 1 ≤ m) :
    (insert 1 ((fun n : ℕ => 2 * n) '' A) ∩ Set.Icc 1 m).ncard =
      (A ∩ Set.Icc 1 (m / 2)).ncard + 1 := by
  let T := A ∩ Set.Icc 1 (m / 2)
  have heq : insert 1 ((fun n : ℕ => 2 * n) '' A) ∩ Set.Icc 1 m =
      insert 1 ((fun n : ℕ => 2 * n) '' T) := by
    ext x
    constructor
    · rintro ⟨rfl | ⟨n, hn, rfl⟩, h₁, h₂⟩
      · exact Or.inl rfl
      · change 1 ≤ 2 * n at h₁
        change 2 * n ≤ m at h₂
        exact Or.inr ⟨n, ⟨hn, by omega, by omega⟩, rfl⟩
    · rintro (rfl | ⟨n, ⟨hn, h₁, h₂⟩, rfl⟩)
      · exact ⟨Or.inl rfl, le_rfl, hm⟩
      · refine ⟨Or.inr ⟨n, hn, rfl⟩, ?_⟩
        change 1 ≤ 2 * n ∧ 2 * n ≤ m
        omega
  have hnot : 1 ∉ (fun n : ℕ => 2 * n) '' T := by
    rintro ⟨n, _, hn⟩
    change 2 * n = 1 at hn
    omega
  have hfin : T.Finite := (Set.finite_Icc _ _).inter_of_right _
  rw [heq, Set.ncard_insert_of_notMem hnot (hfin.image _),
    Set.ncard_image_of_injective _ (fun x y h => by omega)]

/-- A finite quantitative reduction to start 1. The endpoint `2*N+1` is
allowed because the final doubled prefix still comes from cutoff `N`. -/
theorem D_shift {M N : ℕ} {d : ℚ} (hM : 1 ≤ M) (hN : M ≤ N) (hd : 0 ≤ d)
    (h : d ≤ D M N) : min (d / 2) (1 / (2 * M - 1 : ℚ)) ≤ D 1 (2 * N + 1) := by
  obtain ⟨S, _, hs, hr⟩ := (le_D_iff hN d).mp h
  refine le_D_of_prefixes (by omega) (sidon_double_insert hs) ?_
  intro m hm hmN
  rw [prefixRatio, ncard_double_insert _ hm, Nat.cast_add, Nat.cast_one,
    le_div_iff₀ (by positivity)]
  let c : ℚ := min (d / 2) (1 / (2 * M - 1 : ℚ))
  have hM' : (1 : ℚ) ≤ M := by exact_mod_cast hM
  have hden : 0 < (2 * M - 1 : ℚ) := by linarith
  have hc : 0 ≤ c := by unfold c; positivity
  have hcM : c * (2 * M - 1) ≤ 1 := (le_div_iff₀ hden).mp (min_le_right _ _)
  by_cases hsmall : m < 2 * M
  · have hm' : (m : ℚ) ≤ 2 * M - 1 := by
      apply le_sub_iff_add_le.mpr
      exact_mod_cast (show m + 1 ≤ 2 * M by omega)
    exact ((mul_le_mul_of_nonneg_left hm' hc).trans hcM).trans (le_add_of_nonneg_left
      (Nat.cast_nonneg _))
  · have ht : M ≤ m / 2 := by omega
    have hpos : (0 : ℚ) < ((m / 2 : ℕ) : ℚ) := by exact_mod_cast (show 0 < m / 2 by omega)
    have hbound := (le_div_iff₀ hpos).mp (hr _ ht (by omega))
    have hm' : (m : ℚ) ≤ 2 * ((m / 2 : ℕ) : ℚ) + 1 := by
      exact_mod_cast (show m ≤ 2 * (m / 2) + 1 by omega)
    have hc1 : c ≤ 1 := by nlinarith
    have hcd : 2 * c ≤ d := by linarith [show c ≤ d / 2 from min_le_left _ _]
    refine (mul_le_mul_of_nonneg_left hm' hc).trans ?_
    linarith [mul_le_mul_of_nonneg_right hcd hpos.le]

/-- The uniform criterion can even require the fixed start 1. -/
theorem part_ii_iff_start_one :
    (∃ A : Set ℕ, A.Infinite ∧ 0 < A.lowerDensity ∧
      IsSidon ((fun a : ℕ => a ^ 3) '' A)) ↔
    ∃ d : ℚ, 0 < d ∧ ∀ N ≥ 1, d ≤ D 1 N := by
  rw [part_ii_iff_uniform_D]
  constructor
  · rintro ⟨M, hM, d, hd, h⟩
    have hden : 0 < (2 * M - 1 : ℚ) := by linarith [show (1 : ℚ) ≤ M by exact_mod_cast hM]
    refine ⟨min (d / 2) (1 / (2 * M - 1 : ℚ)), by positivity, ?_⟩
    intro N hN
    have hk : M ≤ max M N := le_max_left _ _
    exact (D_shift hM hk hd.le (h _ hk)).trans (D_antitone hN (by omega))
  · exact fun h => ⟨1, le_rfl, h⟩

/-- It suffices to test reciprocal integer thresholds. -/
theorem part_ii_iff_reciprocal_D :
    (∃ A : Set ℕ, A.Infinite ∧ 0 < A.lowerDensity ∧
      IsSidon ((fun a : ℕ => a ^ 3) '' A)) ↔
    ∃ k : ℕ, 1 ≤ k ∧ ∀ N ≥ 1, (1 : ℚ) / k ≤ D 1 N := by
  rw [part_ii_iff_start_one]
  constructor
  · rintro ⟨d, hd, h⟩
    obtain ⟨n, hn⟩ := exists_nat_one_div_lt hd
    refine ⟨n + 1, by omega, ?_⟩
    intro N hN
    rw [Nat.cast_add, Nat.cast_one]
    exact hn.le.trans (h N hN)
  · rintro ⟨k, hk, h⟩
    exact ⟨(1 : ℚ) / k, by positivity, h⟩

end Erdos1206
