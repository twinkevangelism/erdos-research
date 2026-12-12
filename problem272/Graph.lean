import FormalConjectures.ErdosProblems.«272»

/-!
# Erdős #272 as a finite clique problem

The graph omits the empty set. A valid family containing it is necessarily
the singleton family {∅}. When N ≥ 1 we can realize that size with the vertex {1}.
-/

namespace Erdos272

open Finset

/-- All nonempty subsets of the ground interval. -/
def vertices (N : ℕ) : Finset (Finset ℕ) :=
  (Icc 1 N).powerset.erase ∅

theorem card_vertices (N : ℕ) : (vertices N).card = 2 ^ N - 1 := by
  have h0 : ∅ ∈ (Icc 1 N).powerset := mem_powerset.mpr (empty_subset _)
  rw [vertices, card_erase_of_mem h0, card_powerset, Nat.card_Icc, Nat.add_sub_cancel]

/-- Adjacency tests only distinct members, with exactly the upstream AP predicate. -/
def arithGraph (N : ℕ) : SimpleGraph ↥(vertices N) where
  Adj S T := S ≠ T ∧ ∃ l > 0, (SetLike.coe (S.val ∩ T.val)).IsAPOfLength l
  symm := ⟨by
    intro S T h
    refine ⟨h.1.symm, ?_⟩
    rw [Finset.inter_comm]
    exact h.2⟩
  loopless := ⟨fun _ h => h.1 rfl⟩

variable {N : ℕ} {A : Finset (Finset ℕ)}

theorem IsArithInterSet.eq_singleton_of_empty_mem
    (hA : IsArithInterSet N A) (h0 : ∅ ∈ A) : A = {∅} := by
  ext S
  rw [mem_singleton]
  constructor
  · intro hS
    by_contra hne
    obtain ⟨l, hl, hAP⟩ := hA.2 hS h0 hne
    exact Set.not_isAPOfLength_empty (α := ℕ) hl (by simpa using hAP)
  · rintro rfl
    exact h0

theorem IsArithInterSet.empty_notMem_of_one_lt_card
    (hA : IsArithInterSet N A) (hcard : 1 < A.card) : ∅ ∉ A := by
  intro h0
  rw [hA.eq_singleton_of_empty_mem h0, card_singleton] at hcard
  exact lt_irrefl _ hcard

/-- Forgetting the vertex membership proofs preserves the pairwise condition. -/
theorem isClique_iff_isArithInterSet (C : Finset ↥(vertices N)) :
    (arithGraph N).IsClique C ↔ IsArithInterSet N (C.image Subtype.val) := by
  constructor
  · intro hC
    constructor
    · intro S hS
      obtain ⟨v, _, rfl⟩ := mem_image.mp hS
      exact (mem_erase.mp v.property).2
    · intro S hS T hT hne
      obtain ⟨v, hv, rfl⟩ := mem_image.mp hS
      obtain ⟨w, hw, rfl⟩ := mem_image.mp hT
      exact (hC hv hw (fun e => hne (congrArg Subtype.val e))).2
  · intro hA v hv w hw hne
    exact ⟨hne, hA.2 (mem_image_of_mem Subtype.val hv) (mem_image_of_mem Subtype.val hw)
      (fun e => hne (Subtype.ext e))⟩

/-- A valid family avoiding ∅ lifts to a clique with exactly the original members. -/
theorem IsArithInterSet.exists_clique_of_empty_notMem
    (hA : IsArithInterSet N A) (h0 : ∅ ∉ A) :
    ∃ C : Finset ↥(vertices N), (arithGraph N).IsClique C ∧ C.image Subtype.val = A := by
  let C := A.subtype (· ∈ vertices N)
  have he : C.image Subtype.val = A := by
    have hm : C.map (Function.Embedding.subtype _) = A :=
      subtype_map_of_mem fun _ hS => mem_erase.mpr ⟨ne_of_mem_of_not_mem hS h0, hA.1 hS⟩
    rw [map_eq_image] at hm
    exact hm
  refine ⟨C, (isClique_iff_isArithInterSet C).mpr ?_, he⟩
  rwa [he]

/-- At every size, including zero and one, the same search decision is obtained. -/
theorem exists_family_iff_exists_isNClique (hN : 1 ≤ N) (k : ℕ) :
    (∃ A, IsArithInterSet N A ∧ A.card = k) ↔ ∃ C, (arithGraph N).IsNClique k C := by
  constructor
  · rintro ⟨A, hA, rfl⟩
    by_cases h0 : ∅ ∈ A
    · rw [hA.eq_singleton_of_empty_mem h0, card_singleton]
      let v : ↥(vertices N) := ⟨{1}, by simp [vertices, hN]⟩
      exact ⟨{v}, SimpleGraph.isNClique_singleton.mpr rfl⟩
    · obtain ⟨C, hC, he⟩ := hA.exists_clique_of_empty_notMem h0
      refine ⟨C, hC, ?_⟩
      rw [← he, card_image_of_injective _ Subtype.val_injective]
  · rintro ⟨C, hC⟩
    refine ⟨C.image Subtype.val, (isClique_iff_isArithInterSet C).mp hC.isClique, ?_⟩
    rw [card_image_of_injective _ Subtype.val_injective, hC.card_eq]

/-- Equality of the upstream extremum and the clique number, with no numerical input. -/
theorem maxArithInterCard_eq_cliqueNum (hN : 1 ≤ N) :
    maxArithInterCard N = (arithGraph N).cliqueNum := by
  unfold maxArithInterCard SimpleGraph.cliqueNum
  congr 1
  ext k
  change (∃ A, ∃ _ : IsArithInterSet N A, A.card = k) ↔ ∃ C, (arithGraph N).IsNClique k C
  simp only [exists_prop]
  exact exists_family_iff_exists_isNClique hN k

/-- A negative decision at size k excludes all families of size at least k. -/
theorem maxArithInterCard_lt_iff_cliqueFree (hN : 1 ≤ N) (k : ℕ) :
    maxArithInterCard N < k ↔ (arithGraph N).CliqueFree k := by
  rw [maxArithInterCard_eq_cliqueNum hN]
  constructor
  · intro h C hC
    have hc := hC.isClique.card_le_cliqueNum
    rw [hC.card_eq] at hc
    exact (not_le_of_gt h) hc
  · intro h
    by_contra! hle
    obtain ⟨C, hC⟩ := (arithGraph N).exists_isNClique_cliqueNum
    exact SimpleGraph.CliqueFree.mono hle h C hC

end Erdos272
