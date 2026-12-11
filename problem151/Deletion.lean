import problem151.SearchReduction
import Mathlib.Combinatorics.SimpleGraph.DeleteEdges

/-! Exact local criterion for deleting an edge while preserving the implication
from freeness in the smaller graph to freeness in the original graph. -/

namespace Erdos151

open Finset SimpleGraph

variable {n : ℕ} {G : SimpleGraph (Fin n)} {x y z : Fin n} {C : Finset (Fin n)}

private theorem clique_after_deletion (hC : G.IsClique (C : Set (Fin n)))
    (h : ¬ (x ∈ C ∧ y ∈ C)) :
    (G.deleteEdges {s(x, y)}).IsClique (C : Set (Fin n)) := by
  intro v hv w hw hne
  refine deleteEdges_adj.mpr ⟨hC hv hw hne, ?_⟩
  intro he
  rcases Sym2.eq_iff.mp (Set.mem_singleton_iff.mp he) with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · exact h ⟨hv, hw⟩
  · exact h ⟨hw, hv⟩

private theorem maximal_after_deletion (hC : G.IsBigMaximalClique C)
    (h : ¬ (x ∈ C ∧ y ∈ C)) : (G.deleteEdges {s(x, y)}).IsBigMaximalClique C := by
  refine ⟨⟨clique_after_deletion hC.1.1 h, ?_⟩, hC.2⟩
  intro T hT hsub
  exact hC.1.le_of_ge (fun a ha b hb hab => (deleteEdges_adj.mp (hT ha hb hab)).1) hsub

/-- The face omitting x has no common neighbor outside the original clique. -/
def ClosedFace (G : SimpleGraph (Fin n)) (C : Finset (Fin n)) (x : Fin n) : Prop :=
  ∀ w, w ∉ C → ¬ ∀ v ∈ C.erase x, G.Adj w v

private theorem maximal_face_iff (hC : G.IsClique (C : Set (Fin n)))
    (hx : x ∈ C) (hy : y ∈ C) (hne : x ≠ y) :
    (G.deleteEdges {s(x, y)}).IsBigMaximalClique (C.erase x) ↔
      3 ≤ C.card ∧ ClosedFace G C x := by
  have hcard := card_erase_of_mem hx
  constructor
  · intro h
    have ht := h.2
    refine ⟨by omega, ?_⟩
    intro w hw hwext
    have hcl : G.IsClique (↑(insert w (C.erase x)) : Set (Fin n)) := by
      rw [coe_insert]
      exact (hC.subset (erase_subset _ _)).insert fun v hv _ => hwext v hv
    have hmiss : x ∉ insert w (C.erase x) := by
      simp [ne_of_mem_of_not_mem hx hw]
    have hnew := clique_after_deletion (x := x) (y := y) hcl (fun hxy => hmiss hxy.1)
    exact hw (mem_of_mem_erase (h.1.le_of_ge hnew (subset_insert _ _) (mem_insert_self _ _)))
  · rintro ⟨ht, hclosed⟩
    have hface := clique_after_deletion (x := x) (y := y)
      (hC.subset (erase_subset x C)) (fun hxy => notMem_erase _ _ hxy.1)
    refine ⟨⟨hface, ?_⟩, by omega⟩
    intro T hT hsub w hw
    have hwC : w ∈ C := by
      by_contra hout
      apply hclosed w hout
      intro v hv
      have hvw := ne_of_mem_of_not_mem (mem_of_mem_erase hv) hout
      exact (deleteEdges_adj.mp (hT hw (hsub hv) hvw.symm)).1
    refine mem_erase.mpr ⟨?_, hwC⟩
    rintro rfl
    have hyT := hsub (mem_erase.mpr ⟨hne.symm, hy⟩)
    exact (deleteEdges_adj.mp (hT hw hyT hne)).2 (Set.mem_singleton _)

/-- An edge deletion lifts every free set if and only if each big maximal
clique through the edge has at least three vertices and at least one closed
face opposite an endpoint. The choice of endpoint may depend on the clique. -/
theorem free_lift_deleteEdge_iff (hxy : G.Adj x y) :
    (∀ S, IsFree (G.deleteEdges {s(x, y)}) S → IsFree G S) ↔
    ∀ C, G.IsBigMaximalClique C → x ∈ C → y ∈ C →
      3 ≤ C.card ∧ (ClosedFace G C x ∨ ClosedFace G C y) := by
  constructor
  · intro hlift C hC hx hy
    have hn : ¬ IsFree (G.deleteEdges {s(x, y)}) C := fun h => hlift C h hC Subset.rfl
    unfold IsFree at hn
    push Not at hn
    obtain ⟨T, hT, hsub⟩ := hn
    by_cases hxt : x ∉ T
    · have hs : T ⊆ C.erase x := subset_erase.mpr ⟨hsub, hxt⟩
      have hcl := clique_after_deletion (x := x) (y := y)
        (hC.1.1.subset (erase_subset x C)) (fun h => notMem_erase _ _ h.1)
      have he := Subset.antisymm hs (hT.1.le_of_ge hcl hs)
      obtain ⟨ht, hclosed⟩ := (maximal_face_iff hC.1.1 hx hy hxy.ne).mp (he ▸ hT)
      exact ⟨ht, Or.inl hclosed⟩
    · have hxT := not_not.mp hxt
      have hyT : y ∉ T := fun hyT =>
        (deleteEdges_adj.mp (hT.1.1 hxT hyT hxy.ne)).2 (Set.mem_singleton _)
      have hs : T ⊆ C.erase y := subset_erase.mpr ⟨hsub, hyT⟩
      have hcl := clique_after_deletion (x := x) (y := y)
        (hC.1.1.subset (erase_subset y C)) (fun h => notMem_erase _ _ h.2)
      have he := Subset.antisymm hs (hT.1.le_of_ge hcl hs)
      have he' : (G.deleteEdges {s(y, x)}).IsBigMaximalClique (C.erase y) := by
        rw [Sym2.eq_swap (a := y), ← he]
        exact hT
      obtain ⟨ht, hclosed⟩ := (maximal_face_iff hC.1.1 hy hx hxy.ne.symm).mp he'
      exact ⟨ht, Or.inr hclosed⟩
  · intro h S hS C hC hsub
    by_cases hboth : x ∈ C ∧ y ∈ C
    · obtain ⟨hx, hy⟩ := hboth
      obtain ⟨ht, hclosed | hclosed⟩ := h C hC hx hy
      · exact hS ((maximal_face_iff hC.1.1 hx hy hxy.ne).mpr ⟨ht, hclosed⟩)
          ((erase_subset _ _).trans hsub)
      · have hface := (maximal_face_iff hC.1.1 hy hx hxy.ne.symm).mpr ⟨ht, hclosed⟩
        rw [Sym2.eq_swap (a := y)] at hface
        exact hS hface ((erase_subset _ _).trans hsub)
    · exact hS (maximal_after_deletion hC hboth) hsub

/-- Inside the open neighborhood of y, adjacent twins x and z allow
deletion of xy. Every maximal clique containing xy also contains z. -/
theorem free_lift_deleteEdge_of_link_twins (hxy : G.Adj x y) (hxz : G.Adj x z)
    (hyz : G.Adj y z)
    (htwin : ∀ w, G.Adj y w → w ≠ x → w ≠ z → (G.Adj w x ↔ G.Adj w z)) :
    ∀ S, IsFree (G.deleteEdges {s(x, y)}) S → IsFree G S := by
  apply (free_lift_deleteEdge_iff hxy).mpr
  intro C hC hx hy
  have hz : z ∈ C := by
    have hcl : G.IsClique (↑(insert z C) : Set (Fin n)) := by
      rw [coe_insert]
      apply hC.1.1.insert
      intro w hw hzw
      by_cases hwx : w = x
      · exact hwx.symm ▸ hxz.symm
      by_cases hwy : w = y
      · exact hwy.symm ▸ hyz.symm
      have hyw := hC.1.1 hy hw (Ne.symm hwy)
      exact ((htwin w hyw hwx hzw.symm).mp (hC.1.1 hw hx hwx)).symm
    exact hC.1.le_of_ge hcl (subset_insert _ _) (mem_insert_self _ _)
  have hthree : 3 ≤ C.card := by
    have hsub : ({x, y, z} : Finset (Fin n)) ⊆ C :=
      insert_subset hx (insert_subset hy (singleton_subset_iff.mpr hz))
    have hc := card_le_card hsub
    rwa [card_insert_of_notMem (by simp [hxy.ne, hxz.ne]), card_pair hyz.ne] at hc
  refine ⟨hthree, Or.inl ?_⟩
  intro w hw hext
  have hwy := hext y (mem_erase.mpr ⟨hxy.ne.symm, hy⟩)
  have hwz := hext z (mem_erase.mpr ⟨hxz.ne.symm, hz⟩)
  have hwx := (htwin w hwy.symm (ne_of_mem_of_not_mem hx hw).symm hwz.ne).mpr hwz
  have hcl : G.IsClique (↑(insert w C) : Set (Fin n)) := by
    rw [coe_insert]
    apply hC.1.1.insert
    intro v hv _
    by_cases hvx : v = x
    · exact hvx.symm ▸ hwx
    · exact hext v (mem_erase.mpr ⟨hvx, hv⟩)
  exact hw (hC.1.le_of_ge hcl (subset_insert _ _) (mem_insert_self _ _))

/-- If xy has no common neighbor outside a marked clique Q, it belongs
to Q alone among maximal cliques. A closed face opposite x then certifies
that xy can be deleted. -/
theorem free_lift_deleteEdge_of_closed_face {Q : Finset (Fin n)}
    (hQ : G.IsClique (Q : Set (Fin n))) (hsize : 3 ≤ Q.card)
    (hx : x ∈ Q) (hy : y ∈ Q) (hne : x ≠ y)
    (hcommon : ∀ w, G.Adj x w → G.Adj y w → w ∈ Q)
    (hclosed : ClosedFace G Q x) :
    ∀ S, IsFree (G.deleteEdges {s(x, y)}) S → IsFree G S := by
  apply (free_lift_deleteEdge_iff (hQ hx hy hne)).mpr
  intro C hC hxC hyC
  have hsub : C ⊆ Q := by
    intro w hw
    by_cases hwx : w = x
    · exact hwx.symm ▸ hx
    by_cases hwy : w = y
    · exact hwy.symm ▸ hy
    exact hcommon w (hC.1.1 hxC hw (Ne.symm hwx)) (hC.1.1 hyC hw (Ne.symm hwy))
  have heq := Subset.antisymm hsub (hC.1.le_of_ge hQ hsub)
  rw [heq]
  exact ⟨hsize, Or.inl hclosed⟩

end Erdos151
