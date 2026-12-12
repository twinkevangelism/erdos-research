import problem272.Graph

/-!
# Small members and transversals in Erdős #272

A one- or two-point set can be added exactly when it meets every member.
The split by members applies to arbitrary feasible families. The converse
from a transversal to actual membership requires maximality.
-/

namespace Erdos272

open Finset

variable {N x y : ℕ} {A : Finset (Finset ℕ)} {S T : Finset ℕ}

/-- A nonempty intersection with a pair is automatically an arithmetic progression. -/
theorem isAP_of_card_le_two (hne : S.Nonempty) (hsize : S.card ≤ 2) :
    ∃ l > 0, (SetLike.coe S).IsAPOfLength l := by
  have hpos := card_pos.mpr hne
  rcases (show S.card = 1 ∨ S.card = 2 by omega) with h | h
  · obtain ⟨z, rfl⟩ := card_eq_one.mp h
    exact ⟨1, zero_lt_one, Set.IsAPOfLength.one.mpr ⟨z, coe_singleton _⟩⟩
  · obtain ⟨u, v, huv, rfl⟩ := card_eq_two.mp h
    refine ⟨2, zero_lt_two, ?_⟩
    rw [coe_insert, coe_singleton]
    rcases lt_or_gt_of_ne huv with hlt | hgt
    · exact Nat.isAPOfLength_pair hlt
    · rw [Set.pair_comm]
      exact Nat.isAPOfLength_pair hgt

namespace IsArithInterSet

theorem inter_nonempty (hA : IsArithInterSet N A) (hS : S ∈ A) (hT : T ∈ A) (hne : S ≠ T) :
    (S ∩ T).Nonempty := by
  obtain ⟨l, hl, hAP⟩ := hA.2 hS hT hne
  by_contra h
  rw [not_nonempty_iff_eq_empty.mp h, coe_empty] at hAP
  exact Set.not_isAPOfLength_empty hl hAP

/-- Repeated endpoints are allowed, covering singleton members too. -/
theorem pair_hits (hA : IsArithInterSet N A) (hp : {x, y} ∈ A) :
    ∀ T ∈ A, x ∈ T ∨ y ∈ T := by
  intro T hT
  by_cases he : ({x, y} : Finset ℕ) = T
  · subst T
    exact Or.inl (mem_insert_self _ _)
  obtain ⟨z, hz⟩ := hA.inter_nonempty hp hT he
  obtain ⟨hzp, hzT⟩ := mem_inter.mp hz
  rcases mem_insert.mp hzp with rfl | hy
  · exact Or.inl hzT
  · exact Or.inr ((mem_singleton.mp hy) ▸ hzT)

theorem common_of_singleton_mem (hA : IsArithInterSet N A) (hx : {x} ∈ A) :
    ∀ T ∈ A, x ∈ T := by
  have hp : ({x, x} : Finset ℕ) ∈ A := by simpa using hx
  intro T hT
  exact (hA.pair_hits hp T hT).elim id id

theorem insert_pair_iff (hA : IsArithInterSet N A) (hx : x ∈ Icc 1 N) (hy : y ∈ Icc 1 N) :
    IsArithInterSet N (insert {x, y} A) ↔ ∀ T ∈ A, x ∈ T ∨ y ∈ T := by
  constructor
  · intro h T hT
    exact h.pair_hits (mem_insert_self _ _) T (mem_insert_of_mem hT)
  · intro hit
    have compat (U : Finset ℕ) (hU : U ∈ A) :
        ∃ l > 0, (SetLike.coe (({x, y} : Finset ℕ) ∩ U)).IsAPOfLength l := by
      refine isAP_of_card_le_two ?_ ((card_le_card inter_subset_left).trans card_le_two)
      rcases hit U hU with h | h
      · exact ⟨x, mem_inter.mpr ⟨mem_insert_self _ _, h⟩⟩
      · exact ⟨y, mem_inter.mpr ⟨by simp, h⟩⟩
    have hp : ({x, y} : Finset ℕ) ⊆ Icc 1 N := insert_subset hx (singleton_subset_iff.mpr hy)
    refine ⟨insert_subset (mem_powerset.mpr hp) hA.1, ?_⟩
    intro U hU V hV hne
    rcases mem_insert.mp hU with rfl | hu <;> rcases mem_insert.mp hV with rfl | hv
    · exact (hne rfl).elim
    · exact compat _ hv
    · rw [Finset.inter_comm]
      exact compat _ hu
    · exact hA.2 hu hv hne

/-- Every maximum family contains all its one- and two-point transversals. -/
theorem pair_mem_iff_of_max (hA : IsArithInterSet N A)
    (hmax : A.card = maxArithInterCard N) (hx : x ∈ Icc 1 N) (hy : y ∈ Icc 1 N) :
    {x, y} ∈ A ↔ ∀ T ∈ A, x ∈ T ∨ y ∈ T := by
  refine ⟨fun hp => hA.pair_hits hp, ?_⟩
  intro hit
  by_contra hp
  have hN := (mem_Icc.mp hx).1.trans (mem_Icc.mp hx).2
  obtain ⟨C, hC⟩ := (exists_family_iff_exists_isNClique hN _).mp
    ⟨_, (hA.insert_pair_iff hx hy).mpr hit, card_insert_of_notMem hp⟩
  have hle := hC.isClique.card_le_cliqueNum
  rw [hC.card_eq, ← maxArithInterCard_eq_cliqueNum hN, ← hmax] at hle
  exact Nat.not_succ_le_self _ hle

theorem two_le_card_of_no_common (hA : IsArithInterSet N A) (hsize : 1 < A.card)
    (hno : ¬∃ z, ∀ T ∈ A, z ∈ T) (hS : S ∈ A) : 2 ≤ S.card := by
  have hpos := card_pos.mpr (nonempty_iff_ne_empty.mpr
    (ne_of_mem_of_not_mem hS (hA.empty_notMem_of_one_lt_card hsize)))
  by_contra! h
  obtain ⟨z, rfl⟩ := card_eq_one.mp (show S.card = 1 by omega)
  exact hno ⟨z, hA.common_of_singleton_mem hS⟩

/-- In the nonstar pair case both one-sided classes occur. -/
theorem pair_or_min_three (hA : IsArithInterSet N A) (hsize : 1 < A.card)
    (hno : ¬∃ z, ∀ T ∈ A, z ∈ T) :
    (∃ x y, x ≠ y ∧ {x, y} ∈ A ∧ (∀ T ∈ A, x ∈ T ∨ y ∈ T) ∧
      (∃ U ∈ A, x ∈ U ∧ y ∉ U) ∧ (∃ V ∈ A, y ∈ V ∧ x ∉ V)) ∨
    (∀ S ∈ A, 3 ≤ S.card) := by
  by_cases h : ∀ S ∈ A, 3 ≤ S.card
  · exact Or.inr h
  push Not at h
  obtain ⟨S, hS, hsmall⟩ := h
  have htwo := hA.two_le_card_of_no_common hsize hno hS
  obtain ⟨x, y, hxy, rfl⟩ := card_eq_two.mp (show S.card = 2 by omega)
  have hit := hA.pair_hits hS
  push Not at hno
  obtain ⟨U, hU, hy⟩ := hno y
  obtain ⟨V, hV, hx⟩ := hno x
  exact Or.inl ⟨x, y, hxy, hS, hit, ⟨U, hU, (hit U hU).resolve_right hy, hy⟩,
    V, hV, (hit V hV).resolve_left hx, hx⟩

end IsArithInterSet

end Erdos272

namespace Erdos272

open Finset

/-- Keep a chosen member and enough witnesses to preserve empty total intersection
when restricting to any size between N + 1 and the original family size. -/
theorem IsArithInterSet.exists_subfamily_no_common
    {N k : ℕ} {A : Finset (Finset ℕ)} {S : Finset ℕ}
    (hA : IsArithInterSet N A) (hS : S ∈ A)
    (hno : ¬∃ z, ∀ T ∈ A, z ∈ T) (hk : N + 1 ≤ k) (hsize : k ≤ A.card) :
    ∃ B ⊆ A, S ∈ B ∧ B.card = k ∧ IsArithInterSet N B ∧ ¬∃ z, ∀ T ∈ B, z ∈ T := by
  push Not at hno
  let f : ℕ → Finset ℕ := fun i => (hno i).choose
  have hf (i : ℕ) : f i ∈ A ∧ i ∉ f i := (hno i).choose_spec
  let W := (Icc 1 N).image f
  have hW : W ⊆ A := by
    intro T hT
    obtain ⟨i, _, rfl⟩ := mem_image.mp hT
    exact (hf i).1
  have hcard : W.card ≤ N := by
    have h : W.card ≤ (Icc 1 N).card := card_image_le
    rwa [Nat.card_Icc, Nat.add_sub_cancel] at h
  have hsmall : (insert S W).card ≤ k :=
    (card_insert_le S W).trans ((Nat.succ_le_succ hcard).trans hk)
  obtain ⟨B, hWB, hBA, hBk⟩ :=
    exists_subsuperset_card_eq (insert_subset hS hW) hsmall hsize
  have hSB : S ∈ B := hWB (mem_insert_self _ _)
  refine ⟨B, hBA, hSB, hBk, ⟨hBA.trans hA.1, ?_⟩, ?_⟩
  · intro U hU V hV hne
    exact hA.2 (hBA hU) (hBA hV) hne
  · rintro ⟨z, hz⟩
    have hzN : z ∈ Icc 1 N := (mem_powerset.mp (hA.1 hS)) (hz S hSB)
    have hzW : f z ∈ W := mem_image_of_mem f hzN
    exact (hf z).2 (hz (f z) (hWB (mem_insert_of_mem hzW)))

end Erdos272
