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

import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Nat.Find
namespace Erdos272.Minimality
open Finset

def IsArithInterSet (N : ℕ) (A : Finset (Finset ℕ)) : Prop :=
  A ⊆ (Finset.Icc 1 N).powerset ∧
    (SetLike.coe A).Pairwise fun S T ↦ ∃ l > 0, (SetLike.coe (S ∩ T)).IsAPOfLength l

/-!
# Minimizing the sum of sizes in Erdős 272

Fix the number of members and a subfamily P which must be kept. The choice
P = ∅ is unrestricted. A replacement can change which progressions are
covered, so no profile is imposed during minimization.
-/

namespace IsArithInterSet

open Finset

variable {N : ℕ} {A P : Finset (Finset ℕ)} {S U : Finset ℕ}

/-- A feasible starting family admits a minimum at the same size, keeping P. -/
theorem exists_minimum_size_sum (hA : IsArithInterSet N A) (hP : P ⊆ A) :
    ∃ B, IsArithInterSet N B ∧ B.card = A.card ∧ P ⊆ B ∧
      ∀ C, IsArithInterSet N C → C.card = B.card → P ⊆ C →
        (∑ T ∈ B, T.card) ≤ ∑ T ∈ C, T.card := by
  classical
  let p : ℕ → Prop := fun k => ∃ C, IsArithInterSet N C ∧ C.card = A.card ∧
    P ⊆ C ∧ (∑ T ∈ C, T.card) = k
  have hex : ∃ k, p k := ⟨_, A, hA, rfl, hP, rfl⟩
  obtain ⟨B, hB, hcard, hkeep, hcost⟩ := Nat.find_spec hex
  refine ⟨B, hB, hcard, hkeep, ?_⟩
  intro C hC hc hp
  rw [hcost]
  exact Nat.find_min' hex ⟨C, hC, hc.trans hcard, hp, rfl⟩

/-- If U can replace an unprotected owner and is compatible with every
other member, a minimum already contains U. -/
theorem mem_of_minimum_size_sum (hA : IsArithInterSet N A) (hP : P ⊆ A)
    (hmin : ∀ C, IsArithInterSet N C → C.card = A.card → P ⊆ C →
      (∑ T ∈ A, T.card) ≤ ∑ T ∈ C, T.card)
    (hS : S ∈ A) (hfree : S ∉ P) (hsub : U ⊆ S)
    (hcompat : ∀ T ∈ A, T ≠ S → ∃ l > 0, (SetLike.coe (U ∩ T)).IsAPOfLength l) :
    U ∈ A := by
  by_contra hm
  have hlt : U.card < S.card :=
    card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨hsub, fun he => hm (he.symm ▸ hS)⟩)
  have hnew : U ∉ A.erase S := fun h => hm (mem_of_mem_erase h)
  have hgood : IsArithInterSet N (insert U (A.erase S)) := by
    refine ⟨insert_subset (mem_powerset.mpr (hsub.trans (mem_powerset.mp (hA.1 hS))))
      ((erase_subset _ _).trans hA.1), ?_⟩
    intro V hV W hW hne
    rcases mem_insert.mp hV with rfl | hv <;> rcases mem_insert.mp hW with rfl | hw
    · exact (hne rfl).elim
    · exact hcompat _ (mem_erase.mp hw).2 (mem_erase.mp hw).1
    · rw [Finset.inter_comm]
      exact hcompat _ (mem_erase.mp hv).2 (mem_erase.mp hv).1
    · exact hA.2 (mem_erase.mp hv).2 (mem_erase.mp hw).2 hne
  have hcard : (insert U (A.erase S)).card = A.card := by
    rw [card_insert_of_notMem hnew, card_erase_add_one hS]
  have hkeep : P ⊆ insert U (A.erase S) := by
    intro T hT
    exact mem_insert_of_mem (mem_erase.mpr ⟨ne_of_mem_of_not_mem hT hfree, hP hT⟩)
  have hle := hmin _ hgood hcard hkeep
  rw [sum_insert hnew, ← sum_erase_add _ _ hS] at hle
  omega

end IsArithInterSet

end Erdos272.Minimality
