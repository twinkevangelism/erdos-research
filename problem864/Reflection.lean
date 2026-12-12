module

public import FormalConjectures.ErdosProblems.«864»

/-!
# Positive differences and exceptional endpoints for Erdős problem 864

A start `x` of a difference `d` records the pair `(x, x+d)`. Two different starts
force a repeated sum even when the pairs have a common endpoint. The results
below use only the upstream definitions of representations and admissibility.
-/

@[expose] public section

open scoped Finset

namespace Erdos864

/-- Starting points of the pairs in `A` at distance `d`. -/
def differenceStarts (A : Finset ℕ) (d : ℕ) : Finset ℕ :=
  A.filter fun x ↦ x + d ∈ A

/-- Elements involved in any repeated sum, including a possible diagonal pair. -/
def repeatedEndpoints (A : Finset ℕ) : Finset ℕ :=
  A.filter fun x ↦ ∃ y ∈ A, 1 < #(sumRepresentations A (x + y))

variable {A : Finset ℕ} {d x y s : ℕ}

/-- The two cross pairs are distinct even if `y = x+d`, when one pair is diagonal. -/
theorem repeated_sum_of_distinct_starts (hd : 0 < d)
    (hx : x ∈ differenceStarts A d) (hy : y ∈ differenceStarts A d) (hne : x ≠ y) :
    1 < #(sumRepresentations A (x + y + d)) := by
  suffices ordered : ∀ a b, a ∈ differenceStarts A d → b ∈ differenceStarts A d → a < b →
      1 < #(sumRepresentations A (a + b + d)) by
    rcases lt_or_gt_of_ne hne with h | h
    · exact ordered x y hx hy h
    · rw [Nat.add_comm x y]
      exact ordered y x hy hx h
  intro a b ha hb hab
  obtain ⟨ha, had⟩ := Finset.mem_filter.mp ha
  obtain ⟨hb, hbd⟩ := Finset.mem_filter.mp hb
  refine Finset.one_lt_card.mpr
    ⟨(a, b + d), ?_, (min b (a + d), max b (a + d)), ?_, ?_⟩
  · exact Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨ha, hbd⟩, by dsimp; omega⟩
  · have hlo : min b (a + d) ∈ A := (min_choice b (a + d)).elim
      (fun h ↦ h.symm ▸ hb) (fun h ↦ h.symm ▸ had)
    have hhi : max b (a + d) ∈ A := (max_choice b (a + d)).elim
      (fun h ↦ h.symm ▸ hb) (fun h ↦ h.symm ▸ had)
    exact Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨hlo, hhi⟩, by dsimp; omega⟩
  · intro h
    have := (Prod.mk.inj h).1
    omega

/-- The other start is the reflection of `x+d` in the exceptional sum `s`. -/
theorem reflection_of_distinct_starts (hA : HasAtMostOneRepeatedSum A)
    (hs : 1 < #(sumRepresentations A s)) (hd : 0 < d)
    (hx : x ∈ differenceStarts A d) (hy : y ∈ differenceStarts A d) (hne : x ≠ y) :
    x + y + d = s :=
  hA _ _ (repeated_sum_of_distinct_starts hd hx hy hne) hs

/-- Each positive difference occurs at most twice. No exceptional sum is assumed to exist. -/
theorem card_differenceStarts_le_two (hA : HasAtMostOneRepeatedSum A) (hd : 0 < d) :
    #(differenceStarts A d) ≤ 2 := by
  by_cases h : 1 < #(differenceStarts A d)
  · obtain ⟨a, ha, b, hb, hab⟩ := Finset.one_lt_card.mp h
    have hs := repeated_sum_of_distinct_starts hd ha hb hab
    have hsub : differenceStarts A d ⊆ {a, b} := by
      intro c hc
      by_cases hac : a = c
      · exact Finset.mem_insert.mpr (.inl hac.symm)
      have := reflection_of_distinct_starts hA hs hd ha hc hac
      exact Finset.mem_insert.mpr (.inr (Finset.mem_singleton.mpr (by omega)))
    exact (Finset.card_le_card hsub).trans Finset.card_le_two
  · omega

/-- Among differences internal to the exceptional endpoints, the singletons are
exactly the pairs fixed by reflection. -/
theorem differenceStarts_eq_singleton_iff (hA : HasAtMostOneRepeatedSum A)
    (hs : 1 < #(sumRepresentations A s)) (hd : 0 < d)
    (hx : x ∈ repeatedEndpoints A) (hxd : x + d ∈ repeatedEndpoints A) :
    differenceStarts A d = {x} ↔ x + (x + d) = s := by
  obtain ⟨hx, u, hu, hxu⟩ := Finset.mem_filter.mp hx
  obtain ⟨hxd, v, hv, hxv⟩ := Finset.mem_filter.mp hxd
  have ha : x ∈ differenceStarts A d := Finset.mem_filter.mpr ⟨hx, hxd⟩
  constructor
  · intro heq
    have h₁ := hA _ _ hxu hs
    have h₂ := hA _ _ hxv hs
    have hu' : v + d = u := by omega
    have hv' : v ∈ differenceStarts A d := Finset.mem_filter.mpr ⟨hv, hu'.symm ▸ hu⟩
    rw [heq, Finset.mem_singleton] at hv'
    omega
  · intro heq
    ext y
    rw [Finset.mem_singleton]
    constructor
    · intro hy
      by_contra hne
      have := reflection_of_distinct_starts hA hs hd ha hy (Ne.symm hne)
      omega
    · rintro rfl
      exact ha

/-- If a positive difference repeats, both endpoints of every one of its pairs
participate in a repeated sum. This implication does not require uniqueness of that sum. -/
theorem mem_repeatedEndpoints_of_multiple_starts (hd : 0 < d)
    (h : 1 < #(differenceStarts A d)) (hx : x ∈ differenceStarts A d) :
    x ∈ repeatedEndpoints A ∧ x + d ∈ repeatedEndpoints A := by
  obtain ⟨y, hy, hyx⟩ := Finset.exists_mem_ne h x
  have hr := repeated_sum_of_distinct_starts hd hx hy (Ne.symm hyx)
  obtain ⟨hx, hxd⟩ := Finset.mem_filter.mp hx
  obtain ⟨hy, hyd⟩ := Finset.mem_filter.mp hy
  constructor
  · exact Finset.mem_filter.mpr ⟨hx, y + d, hyd, by rwa [← Nat.add_assoc]⟩
  · exact Finset.mem_filter.mpr ⟨hxd, y, hy, by rwa [Nat.add_right_comm]⟩

/-- Weight exceptional endpoints by `1 / √2` and all other elements by one. -/
noncomputable def endpointWeight (A : Finset ℕ) (x : ℕ) : ℝ :=
  if x ∈ repeatedEndpoints A then 1 / Real.sqrt 2 else 1

/-- Two occurrences of a distance contribute one half each, and a single occurrence
contributes at most one. -/
theorem weighted_difference_le_one (hA : HasAtMostOneRepeatedSum A) (hd : 0 < d) :
    ∑ x ∈ differenceStarts A d, endpointWeight A x * endpointWeight A (x + d) ≤ 1 := by
  by_cases h : 1 < #(differenceStarts A d)
  · calc
      _ = ∑ _x ∈ differenceStarts A d, (1 : ℝ) / 2 := by
        refine Finset.sum_congr rfl fun x hx ↦ ?_
        obtain ⟨h₁, h₂⟩ := mem_repeatedEndpoints_of_multiple_starts hd h hx
        rw [endpointWeight, if_pos h₁, endpointWeight, if_pos h₂, ← sq, div_pow,
          Real.sq_sqrt (by norm_num), one_pow]
      _ ≤ 1 := by
        have hcard : (#(differenceStarts A d) : ℝ) ≤ 2 := by
          exact_mod_cast card_differenceStarts_le_two hA hd
        rw [Finset.sum_const, nsmul_eq_mul]
        linarith
  · have hw (z : ℕ) : endpointWeight A z ∈ Set.Icc (0 : ℝ) 1 := by
      unfold endpointWeight
      split
      · exact ⟨by positivity, one_div_le_one_div_of_le (by norm_num)
          (Real.one_le_sqrt.mpr (by norm_num)) |>.trans (by norm_num)⟩
      · exact ⟨zero_le_one, le_rfl⟩
    calc
      _ ≤ ∑ _x ∈ differenceStarts A d, (1 : ℝ) := by
        refine Finset.sum_le_sum fun x _ ↦ ?_
        exact (mul_le_of_le_one_left (hw (x + d)).1 (hw x).2).trans (hw (x + d)).2
      _ ≤ 1 := by
        rw [Finset.sum_const, nsmul_eq_mul, mul_one]
        exact_mod_cast le_of_not_gt h

/-- A sum with a constant value on the exceptional endpoints and one elsewhere. -/
theorem sum_on_repeatedEndpoints (A : Finset ℕ) (c : ℝ) :
    (∑ x ∈ A, if x ∈ repeatedEndpoints A then c else 1) =
      (#A : ℝ) - #(repeatedEndpoints A) + #(repeatedEndpoints A) * c := by
  have hsub : repeatedEndpoints A ⊆ A := Finset.filter_subset _ _
  calc
    _ = ∑ x ∈ A, (1 + if x ∈ repeatedEndpoints A then c - 1 else 0) := by
      refine Finset.sum_congr rfl fun x _ ↦ ?_
      split <;> ring
    _ = _ := by
      rw [Finset.sum_add_distrib, Finset.sum_ite_mem, Finset.inter_eq_right.mpr hsub,
        Finset.sum_const, Finset.sum_const, nsmul_eq_mul, nsmul_eq_mul]
      ring

/-- Total mass of the weighted set. -/
theorem sum_endpointWeight (A : Finset ℕ) :
    ∑ x ∈ A, endpointWeight A x =
      (#A : ℝ) - #(repeatedEndpoints A) + #(repeatedEndpoints A) / Real.sqrt 2 := by
  unfold endpointWeight
  rw [sum_on_repeatedEndpoints]
  ring

/-- The diagonal of the weighted difference counts. -/
theorem sum_sq_endpointWeight (A : Finset ℕ) :
    ∑ x ∈ A, endpointWeight A x ^ 2 = (#A : ℝ) - #(repeatedEndpoints A) / 2 := by
  calc
    _ = ∑ x ∈ A, if x ∈ repeatedEndpoints A then (1 : ℝ) / 2 else 1 := by
      refine Finset.sum_congr rfl fun x _ ↦ ?_
      unfold endpointWeight
      split
      · rw [div_pow, Real.sq_sqrt (by norm_num), one_pow]
      · rw [one_pow]
    _ = _ := by rw [sum_on_repeatedEndpoints]; ring

/-- Weight at the point `t` in the translate `A+i`, extended by zero. -/
noncomputable def shiftedWeight (A : Finset ℕ) (i t : ℕ) : ℝ :=
  ∑ x ∈ A, if x + i = t then endpointWeight A x else 0

variable {I S : Finset ℕ} {i j : ℕ}

/-- Summation against a translate whose support is contained in `I`. -/
theorem sum_shiftedWeight_mul (hi : ∀ x ∈ A, x + i ∈ I) (f : ℕ → ℝ) :
    ∑ t ∈ I, shiftedWeight A i t * f t = ∑ x ∈ A, endpointWeight A x * f (x + i) := by
  simp only [shiftedWeight, Finset.sum_mul, ite_mul, zero_mul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun x hx ↦ ?_
  rw [Finset.sum_ite_eq, if_pos (hi x hx)]

/-- The inner product of two translates is a single weighted difference count. -/
theorem shiftedWeight_inner (hi : ∀ x ∈ A, x + i ∈ I) (hji : j ≤ i) :
    ∑ t ∈ I, shiftedWeight A i t * shiftedWeight A j t =
      ∑ x ∈ differenceStarts A (i - j), endpointWeight A x * endpointWeight A (x + (i - j)) := by
  rw [sum_shiftedWeight_mul hi, differenceStarts, Finset.sum_filter]
  refine Finset.sum_congr rfl fun x _ ↦ ?_
  have heq (y : ℕ) : y + j = x + i ↔ y = x + (i - j) := by omega
  simp only [shiftedWeight, heq, Finset.sum_ite_eq', mul_ite, mul_zero]

/-- Every off-diagonal inner product is at most one. The diagonal is exact. -/
theorem shiftedWeight_inner_le (hA : HasAtMostOneRepeatedSum A)
    (hi : ∀ x ∈ A, x + i ∈ I) (hj : ∀ x ∈ A, x + j ∈ I) :
    ∑ t ∈ I, shiftedWeight A i t * shiftedWeight A j t ≤
      1 + if i = j then (#A : ℝ) - #(repeatedEndpoints A) / 2 - 1 else 0 := by
  rcases lt_trichotomy i j with hij | rfl | hji
  · simp only [if_neg hij.ne, add_zero, mul_comm (shiftedWeight A i _)]
    rw [shiftedWeight_inner hj hij.le]
    exact weighted_difference_le_one hA (by omega)
  · rw [shiftedWeight_inner hi le_rfl, Nat.sub_self, if_pos rfl]
    have hzero : differenceStarts A 0 = A := by ext x; simp [differenceStarts]
    rw [hzero]
    simp only [Nat.add_zero, ← sq, sum_sq_endpointWeight]
    linarith
  · rw [shiftedWeight_inner hi hji.le, if_neg hji.ne', add_zero]
    exact weighted_difference_le_one hA (by omega)

/-- Second moment for arbitrary finite shifts `S` covered by an ambient set `I`. -/
theorem sum_sq_shiftedWeight_le (hA : HasAtMostOneRepeatedSum A)
    (hI : ∀ i ∈ S, ∀ x ∈ A, x + i ∈ I) :
    ∑ t ∈ I, (∑ i ∈ S, shiftedWeight A i t) ^ 2 ≤
      (#S : ℝ) * (#S + ((#A : ℝ) - #(repeatedEndpoints A) / 2 - 1)) := by
  simp only [sq, Finset.sum_mul]
  rw [Finset.sum_comm]
  calc
    _ ≤ ∑ _i ∈ S, ((#S : ℝ) + ((#A : ℝ) - #(repeatedEndpoints A) / 2 - 1)) := by
      refine Finset.sum_le_sum fun i hi ↦ ?_
      simp only [Finset.mul_sum]
      rw [Finset.sum_comm]
      calc
        _ ≤ ∑ j ∈ S, (1 + if i = j then (#A : ℝ) - #(repeatedEndpoints A) / 2 - 1 else 0) :=
          Finset.sum_le_sum fun j hj ↦ shiftedWeight_inner_le hA (hI i hi) (hI j hj)
        _ = _ := by
          rw [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul, mul_one,
            Finset.sum_ite_eq, if_pos hi]
    _ = _ := by rw [Finset.sum_const, nsmul_eq_mul]

/-- A weighted size bound using the support of an arbitrary nonempty family of translates. -/
theorem weighted_translate_bound (hA : HasAtMostOneRepeatedSum A)
    (hS : S.Nonempty) (hI : ∀ i ∈ S, ∀ x ∈ A, x + i ∈ I) :
    ((#A : ℝ) - #(repeatedEndpoints A) + #(repeatedEndpoints A) / Real.sqrt 2) ^ 2 ≤
      (#I : ℝ) * (1 + ((#A : ℝ) - #(repeatedEndpoints A) / 2 - 1) / #S) := by
  have hmass : (∑ t ∈ I, ∑ i ∈ S, shiftedWeight A i t) =
      (#S : ℝ) * ∑ x ∈ A, endpointWeight A x := by
    rw [Finset.sum_comm, ← nsmul_eq_mul, ← Finset.sum_const]
    refine Finset.sum_congr rfl fun i hi ↦ ?_
    simpa only [mul_one] using sum_shiftedWeight_mul (hI i hi) (fun _ ↦ 1)
  have hcs := sq_sum_le_card_mul_sum_sq (s := I) (f := fun t ↦ ∑ i ∈ S, shiftedWeight A i t)
  have h := hcs.trans (mul_le_mul_of_nonneg_left (sum_sq_shiftedWeight_le hA hI)
    (Nat.cast_nonneg _))
  rw [hmass, sum_endpointWeight, mul_pow] at h
  have hpos : (0 : ℝ) < #S := by exact_mod_cast Finset.card_pos.mpr hS
  apply le_of_mul_le_mul_left _ (pow_pos hpos 2)
  refine h.trans (le_of_eq ?_)
  field_simp

/-- Finite weighted bound on `[1,N]` for every positive integer shift count `h`.
The endpoint set is empty in the Sidon case. -/
theorem weighted_interval_bound {N h : ℕ} (hsub : A ⊆ Finset.Icc 1 N)
    (hA : HasAtMostOneRepeatedSum A) (hh : 0 < h) :
    ((#A : ℝ) - #(repeatedEndpoints A) + #(repeatedEndpoints A) / Real.sqrt 2) ^ 2 ≤
      ((N : ℝ) + h - 1) * (1 + ((#A : ℝ) - #(repeatedEndpoints A) / 2 - 1) / h) := by
  have hS : (Finset.range h).Nonempty := ⟨0, Finset.mem_range.mpr hh⟩
  have hI : ∀ i ∈ Finset.range h, ∀ x ∈ A, x + i ∈ Finset.Icc 1 (N + h - 1) := by
    intro i hi x hx
    have := Finset.mem_range.mp hi
    have := Finset.mem_Icc.mp (hsub hx)
    exact Finset.mem_Icc.mpr (by omega)
  have hbound := weighted_translate_bound hA hS hI
  rw [Finset.card_range, Nat.card_Icc, Nat.add_sub_cancel, Nat.cast_sub (by omega),
    Nat.cast_add, Nat.cast_one] at hbound
  exact hbound

/-- Taking the ceiling of `N^(3/4)` shifts gives an explicit lower-order term. -/
theorem weighted_interval_explicit {N : ℕ} (hN : 0 < N) (hsub : A ⊆ Finset.Icc 1 N)
    (hA : HasAtMostOneRepeatedSum A) :
    (#A : ℝ) - #(repeatedEndpoints A) + #(repeatedEndpoints A) / Real.sqrt 2 ≤
      Real.sqrt N + Real.sqrt (Real.sqrt N) + 1 / 2 := by
  let u := Real.sqrt (Real.sqrt N)
  let h := ⌈u ^ 3⌉₊
  let T := (N : ℝ) + h - 1
  let W := (#A : ℝ) - #(repeatedEndpoints A) + #(repeatedEndpoints A) / Real.sqrt 2
  let Q := (#A : ℝ) - #(repeatedEndpoints A) / 2
  have hu : 1 ≤ u :=
    Real.one_le_sqrt.mpr (Real.one_le_sqrt.mpr (by exact_mod_cast (show 1 ≤ N from hN)))
  have hu₀ : 0 < u := zero_lt_one.trans_le hu
  have hu₂ : u ^ 2 = Real.sqrt N := Real.sq_sqrt (Real.sqrt_nonneg _)
  have hu₄ : u ^ 4 = N := by
    rw [show 4 = 2 * 2 by decide, pow_mul, hu₂, Real.sq_sqrt (by positivity)]
  have hh : 0 < h := Nat.ceil_pos.mpr (by positivity)
  have hh' : (0 : ℝ) < h := by exact_mod_cast hh
  have hT : 0 ≤ T := by
    dsimp [T]
    linarith [show (1 : ℝ) ≤ N by exact_mod_cast (show 1 ≤ N from hN)]
  have hT' : T ≤ u ^ 4 + u ^ 3 := by
    have hupp : (h : ℝ) < u ^ 3 + 1 := Nat.ceil_lt_add_one (by positivity)
    dsimp [T]
    linarith
  have hratio : T / h ≤ u + 1 := by
    apply (div_le_iff₀ hh').mpr
    have hlower : u ^ 3 ≤ (h : ℝ) := Nat.le_ceil _
    have hm := mul_le_mul_of_nonneg_left hlower (show 0 ≤ u + 1 by positivity)
    exact hT'.trans (by nlinarith only [hm])
  have hQ : Q ≤ W := by
    have hroot : Real.sqrt 2 ≤ 2 := by
      exact Real.sqrt_le_iff.mpr ⟨by norm_num, by norm_num⟩
    have hl := one_div_le_one_div_of_le (by positivity) hroot
    have hm := mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg #(repeatedEndpoints A))
    simp only [← mul_div_assoc, mul_one] at hm
    dsimp [Q, W]
    linarith only [hm]
  change W ≤ Real.sqrt N + u + 1 / 2
  rw [← hu₂]
  by_contra! hbig
  have hW : 0 ≤ W - 1 := by nlinarith only [hu, hbig]
  have hupper : W ^ 2 ≤ u ^ 4 + u ^ 3 + (u + 1) * (W - 1) := by
    calc
      W ^ 2 ≤ T * (1 + (Q - 1) / h) := weighted_interval_bound hsub hA hh
      _ = T + T / h * (Q - 1) := by ring
      _ ≤ T + T / h * (W - 1) := by gcongr
      _ ≤ _ := add_le_add hT' (mul_le_mul_of_nonneg_right hratio hW)
  have hprod := mul_pos (sub_pos.mpr hbig) (show 0 < W + u ^ 2 - 1 / 2 by
    nlinarith only [hu, hbig])
  nlinarith only [hupper, hprod, hu]

end Erdos864
