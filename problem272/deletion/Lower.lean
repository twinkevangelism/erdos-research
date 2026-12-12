/-
Copyright 2026 The Formal Conjectures Authors.

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-/
-- Standalone extraction of the pinned predicate at f606af160664c5a10952e9a957b100a1cd45bbeb.
-- The local namespace avoids a name clash. No open statements are imported.
import FormalConjecturesForMathlib.Combinatorics.AP.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Order.Interval.Finset.Nat

namespace Erdos272.Deletion
open Finset

def IsArithInterSet (N : ℕ) (A : Finset (Finset ℕ)) : Prop :=
  A ⊆ (Finset.Icc 1 N).powerset ∧
    (SetLike.coe A).Pairwise fun S T ↦ ∃ l > 0, (SetLike.coe (S ∩ T)).IsAPOfLength l

-- Small-set lemma from problem272/Structural.lean.
variable {S : Finset ℕ}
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

/-- A nonstarred family with the complement of the first point as a member. -/
theorem exists_complement_family {n : ℕ} (hn : 3 ≤ n) :
    ∃ A : Finset (Finset ℕ), IsArithInterSet n A ∧
      (¬∃ z, ∀ T ∈ A, z ∈ T) ∧ (Icc 1 n).erase 1 ∈ A ∧ A.card = n.choose 2 + 1 := by
  let C := (Icc 1 n).erase 1
  let B := C.powersetCard 1 ∪ C.powersetCard 2
  let f : Finset ℕ → Finset ℕ := fun S => insert 1 S
  let F := B.image f
  have h1 : 1 ∈ Icc 1 n := mem_Icc.mpr ⟨le_rfl, by omega⟩
  have hC : 1 ∉ C := notMem_erase _ _
  have subC : C ⊆ Icc 1 n := erase_subset _ _
  have hB {S : Finset ℕ} (h : S ∈ B) : S ⊆ C ∧ 1 ≤ S.card ∧ S.card ≤ 2 := by
    rcases mem_union.mp h with ha | hb
    · obtain ⟨hs, hc⟩ := mem_powersetCard.mp ha
      exact ⟨hs, by omega, by omega⟩
    · obtain ⟨hs, hc⟩ := mem_powersetCard.mp hb
      exact ⟨hs, by omega, by omega⟩
  have hF {T : Finset ℕ} (h : T ∈ F) : 1 ∈ T ∧ T.card ≤ 3 := by
    obtain ⟨S, hS, rfl⟩ := mem_image.mp h
    exact ⟨mem_insert_self _ _, (card_insert_le 1 S).trans (Nat.succ_le_succ (hB hS).2.2)⟩
  have hCF : C ∉ F := fun h => hC (hF h).1
  have cap {T : Finset ℕ} (h : T ∈ F) :
      ∃ l > 0, (SetLike.coe (C ∩ T)).IsAPOfLength l := by
    obtain ⟨S, hS, rfl⟩ := mem_image.mp h
    obtain ⟨hs, hlo, hhi⟩ := hB hS
    have e : C ∩ f S = S := by
      ext x
      constructor
      · intro hx
        obtain ⟨hc, hf⟩ := mem_inter.mp hx
        exact (mem_insert.mp hf).resolve_left (fun h => hC (h ▸ hc))
      · intro hx
        exact mem_inter.mpr ⟨hs hx, mem_insert_of_mem hx⟩
    rw [e]
    exact isAP_of_card_le_two (card_pos.mp hlo) hhi
  refine ⟨insert C F, ⟨insert_subset (mem_powerset.mpr subC) ?_, ?_⟩, ?_,
    mem_insert_self _ _, ?_⟩
  · intro T hT
    obtain ⟨S, hS, rfl⟩ := mem_image.mp hT
    exact mem_powerset.mpr (insert_subset h1 ((hB hS).1.trans subC))
  · intro U hU V hV hne
    rcases mem_insert.mp hU with rfl | hu <;> rcases mem_insert.mp hV with rfl | hv
    · exact (hne rfl).elim
    · exact cap hv
    · rw [Finset.inter_comm]
      exact cap hu
    · refine isAP_of_card_le_two ⟨1, mem_inter.mpr ⟨(hF hu).1, (hF hv).1⟩⟩ ?_
      by_contra! h
      have eu : U ∩ V = U :=
        eq_of_subset_of_card_le inter_subset_left ((hF hu).2.trans h)
      have ev : U ∩ V = V :=
        eq_of_subset_of_card_le inter_subset_right ((hF hv).2.trans h)
      exact hne (eu.symm.trans ev)
  · rintro ⟨z, hz⟩
    have hz1 : z ≠ 1 := (mem_erase.mp (hz C (mem_insert_self _ _))).1
    have pair {x : ℕ} (hx : x ∈ C) : z = x := by
      have hs : ({x} : Finset ℕ) ∈ B :=
        mem_union_left _ (mem_powersetCard.mpr ⟨singleton_subset_iff.mpr hx, card_singleton _⟩)
      have h := hz (f {x}) (mem_insert_of_mem (mem_image_of_mem f hs))
      exact mem_singleton.mp ((mem_insert.mp h).resolve_left hz1)
    have h2 := pair (x := 2) (mem_erase.mpr ⟨by decide, mem_Icc.mpr ⟨by decide, by omega⟩⟩)
    have h3 := pair (x := 3) (mem_erase.mpr ⟨by decide, mem_Icc.mpr ⟨by decide, hn⟩⟩)
    omega
  · have hinj : Set.InjOn f (↑B : Set (Finset ℕ)) := by
      intro S hS T hT he
      have hs : 1 ∉ S := fun h => hC ((hB hS).1 h)
      have ht : 1 ∉ T := fun h => hC ((hB hT).1 h)
      simpa only [f, erase_insert hs, erase_insert ht] using
        congrArg (fun U : Finset ℕ => U.erase 1) he
    have hd : Disjoint (C.powersetCard 1) (C.powersetCard 2) := by
      refine disjoint_left.mpr ?_
      intro S hS hT
      have h := (mem_powersetCard.mp hS).2
      have h' := (mem_powersetCard.mp hT).2
      omega
    have hc : C.card + 1 = n := by
      dsimp [C]
      rw [card_erase_of_mem h1, Nat.card_Icc]
      omega
    have hsum : C.card.choose 1 + C.card.choose 2 = n.choose 2 := by
      rw [← hc]
      exact (Nat.choose_succ_succ C.card 1).symm
    rw [card_insert_of_notMem hCF, show F.card = B.card from card_image_iff.mpr hinj]
    unfold B
    rw [card_union_of_disjoint hd, card_powersetCard, card_powersetCard, hsum]

/-- If the written one-deletion upper bound holds at this anchor, any
larger family must have at least its excess plus one defective traces.
The upper bound is an explicit hypothesis, not a formalized result here. -/
theorem many_defective_traces {n : ℕ} {F : Finset (Finset ℕ)} {A : Finset ℕ}
    (hA : A ⊆ Icc 1 n) (hs : 2 ≤ A.card)
    (bound : ∀ G : Finset (Finset ℕ), IsArithInterSet n G →
      (∀ T ∈ G, 2 ≤ T.card) → A ∈ G → G.card ≤ n.choose 2 + 1)
    (hF : IsArithInterSet n F) (hmin : ∀ T ∈ F, 2 ≤ T.card)
    (hbig : n.choose 2 + 1 < F.card) :
    ∃ B ⊆ F, F.card ≤ n.choose 2 + B.card ∧
      ∀ T ∈ B, ¬ ∃ l > 0, (SetLike.coe (A ∩ T)).IsAPOfLength l := by
  classical
  let good := fun T : Finset ℕ => ∃ l > 0, (SetLike.coe (A ∩ T)).IsAPOfLength l
  let G := F.filter good
  have sub : G ⊆ F := filter_subset _ _
  have bad : A ∉ F := fun h => (Nat.not_lt_of_ge (bound F hF hmin h)) hbig
  have ne : A ∉ G := fun h => bad (sub h)
  have size : ∀ T ∈ insert A G, 2 ≤ T.card := by
    intro T hT
    rcases mem_insert.mp hT with rfl | h
    · exact hs
    · exact hmin T (sub h)
  have ok : IsArithInterSet n (insert A G) := by
    refine ⟨insert_subset (mem_powerset.mpr hA) (sub.trans hF.1), ?_⟩
    intro U hU V hV huv
    rcases mem_insert.mp hU with rfl | hu <;> rcases mem_insert.mp hV with rfl | hv
    · exact (huv rfl).elim
    · exact (mem_filter.mp hv).2
    · rw [Finset.inter_comm]
      exact (mem_filter.mp hu).2
    · exact hF.2 (sub hu) (sub hv) huv
  have h := bound _ ok size (mem_insert_self _ _)
  rw [card_insert_of_notMem ne] at h
  refine ⟨F \ G, sdiff_subset, ?_, ?_⟩
  · rw [card_sdiff_of_subset sub]
    omega
  · intro T hT hgood
    exact (mem_sdiff.mp hT).2 (mem_filter.mpr ⟨(mem_sdiff.mp hT).1, hgood⟩)

end Erdos272.Deletion
