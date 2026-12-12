import problem151.SearchReduction
import Mathlib.Combinatorics.SimpleGraph.DegreeSum

/-! Structural restrictions for order-41 witnesses to Erdős #151. -/

namespace Erdos151

open Finset SimpleGraph

variable {n : ℕ} {G : SimpleGraph (Fin n)} {S T U : Finset (Fin n)}

private theorem IsFree.mono (h : IsFree G T) (hST : S ⊆ T) : IsFree G S :=
  fun _ hC hCS => h hC (hCS.trans hST)

private theorem free_of_indep (h : G.IsIndepSet (S : Set (Fin n))) : IsFree G S := by
  intro C hC hCS
  obtain ⟨v, w, hv, hw, hne⟩ := Finset.one_lt_card_iff.mp (by have := hC.2; omega : 1 < C.card)
  exact h (hCS hv) (hCS hw) hne (hC.1.1 hv hw hne)

private theorem free_union (hS : IsFree G S) (hT : IsFree G T)
    (hST : ∀ v ∈ S, ∀ w ∈ T, ¬ G.Adj v w) : IsFree G (S ∪ T) := by
  intro C hC hCU
  obtain ⟨v, hvC, hvS⟩ := Finset.not_subset.mp (hS hC)
  have hvT := (Finset.mem_union.mp (hCU hvC)).resolve_left hvS
  apply hT hC
  intro w hwC
  rcases Finset.mem_union.mp (hCU hwC) with hwS | hwT
  · exact False.elim (hST w hwS v hvT (hC.1.1 hwC hvC (ne_of_mem_of_not_mem hwS hvS)))
  · exact hwT

private theorem has_indep_pair (h : ¬ G.IsClique (T : Set (Fin n))) :
    ∃ S ⊆ T, G.IsNIndepSet 2 S := by
  classical
  unfold SimpleGraph.IsClique Set.Pairwise at h
  push Not at h
  obtain ⟨v, hv, w, hw, hne, hna⟩ := h
  refine ⟨{v, w}, ?_, ?_, Finset.card_pair hne⟩
  · exact insert_subset hv (singleton_subset_iff.mpr hw)
  · rw [Finset.coe_insert, Finset.coe_singleton, isIndepSet_iff]
    intro a ha b hb hab
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at ha hb
    rcases ha with rfl | rfl <;> rcases hb with rfl | rfl
    · exact (hab rfl).elim
    · exact hna
    · exact fun hadj => hna hadj.symm
    · exact (hab rfl).elim

section DecidableAdj

variable [DecidableRel G.Adj]

private def neighborsIn (G : SimpleGraph (Fin n)) [DecidableRel G.Adj]
    (T : Finset (Fin n)) (v : Fin n) : Finset (Fin n) :=
  G.neighborFinset v ∩ T

private def nonneighborsIn (G : SimpleGraph (Fin n)) [DecidableRel G.Adj]
    (T : Finset (Fin n)) (v : Fin n) : Finset (Fin n) :=
  T \ insert v (G.neighborFinset v)

private theorem card_neighborsIn_add_card_nonneighborsIn {v : Fin n} (hv : v ∈ T) :
    (neighborsIn G T v).card + (nonneighborsIn G T v).card + 1 = T.card := by
  have hsplit : T ∩ insert v (G.neighborFinset v) = insert v (neighborsIn G T v) := by
    ext x
    simp only [neighborsIn, mem_inter, mem_insert]
    constructor
    · rintro ⟨hT, rfl | hN⟩
      · exact Or.inl rfl
      · exact Or.inr ⟨hN, hT⟩
    · rintro (rfl | ⟨hN, hT⟩)
      · exact ⟨hv, Or.inl rfl⟩
      · exact ⟨hT, Or.inr hN⟩
  have hself : v ∉ neighborsIn G T v := by
    simp [neighborsIn, mem_neighborFinset]
  have hc := card_sdiff_add_card_inter T (insert v (G.neighborFinset v))
  rw [hsplit, card_insert_of_notMem hself] at hc
  unfold nonneighborsIn
  omega

private theorem nonneighborsIn_spec {v w : Fin n} (hw : w ∈ nonneighborsIn G T v) :
    w ∈ T ∧ w ≠ v ∧ ¬ G.Adj v w := by
  simpa [nonneighborsIn, mem_neighborFinset] using hw

private theorem free_pair (hT : 3 ≤ T.card) :
    ∃ S ⊆ T, IsFree G S ∧ S.card = 2 := by
  by_cases hcl : G.IsClique (T : Set (Fin n))
  · obtain ⟨v, hv⟩ := card_pos.mp (by omega : 0 < T.card)
    have hh : 2 ≤ (T.erase v).card := by rw [card_erase_of_mem hv]; omega
    obtain ⟨S, hS, hc⟩ := exists_subset_card_eq hh
    have hN : T.erase v ⊆ G.neighborFinset v := by
      intro w hw
      rw [mem_neighborFinset]
      exact hcl hv (mem_of_mem_erase hw) (ne_of_mem_erase hw).symm
    exact ⟨S, hS.trans (erase_subset _ _), (neighborFinset_free G v).mono (hS.trans hN), hc⟩
  · obtain ⟨S, hS, hi, hc⟩ := has_indep_pair hcl
    exact ⟨S, hS, free_of_indep hi, hc⟩

private theorem indep_of_triangleFree_neighbors (h : G.CliqueFreeOn (T : Set (Fin n)) 3)
    {v : Fin n} (hv : v ∈ T) :
    G.IsIndepSet (neighborsIn G T v : Set (Fin n)) := by
  have hi := CliqueFreeOn.of_succ G h hv
  rw [cliqueFreeOn_two] at hi
  apply hi.mono
  intro w hw
  simpa [neighborsIn, mem_neighborFinset, and_comm] using hw

private theorem indep_insert_of_nonneighbors {v : Fin n} {k : ℕ}
    (hS : G.IsNIndepSet k S) (hsub : S ⊆ nonneighborsIn G T v) :
    G.IsNIndepSet (k + 1) (insert v S) := by
  have hv : v ∉ S := fun hm => (nonneighborsIn_spec (hsub hm)).2.1 rfl
  refine ⟨?_, by rw [card_insert_of_notMem hv, hS.2]⟩
  rw [coe_insert, isIndepSet_iff]
  intro a ha b hb hab
  simp only [Set.mem_insert_iff] at ha hb
  rcases ha with rfl | ha <;> rcases hb with rfl | hb
  · exact (hab rfl).elim
  · exact (nonneighborsIn_spec (hsub hb)).2.2
  · exact fun hadj => (nonneighborsIn_spec (hsub ha)).2.2 hadj.symm
  · exact hS.1 ha hb hab

private theorem triangleFree_six_has_indep_three
    (hT : 6 ≤ T.card) (h : G.CliqueFreeOn (T : Set (Fin n)) 3) :
    ∃ S ⊆ T, G.IsNIndepSet 3 S := by
  by_cases hbig : ∃ v ∈ T, 3 ≤ (neighborsIn G T v).card
  · obtain ⟨v, hv, hN⟩ := hbig
    obtain ⟨S, hS, hc⟩ := exists_subset_card_eq hN
    exact ⟨S, hS.trans inter_subset_right,
      (indep_of_triangleFree_neighbors h hv).mono hS, hc⟩
  · push Not at hbig
    obtain ⟨v, hv⟩ := card_pos.mp (by omega : 0 < T.card)
    have hN := hbig v hv
    have hc := card_neighborsIn_add_card_nonneighborsIn (G := G) hv
    obtain ⟨R, hR, hRcard⟩ := exists_subset_card_eq
      (by omega : 3 ≤ (nonneighborsIn G T v).card)
    have hRT : R ⊆ T := hR.trans sdiff_subset
    have hnc : ¬ G.IsClique (R : Set (Fin n)) := fun hcl => h hRT ⟨hcl, hRcard⟩
    obtain ⟨S, hS, hI⟩ := has_indep_pair hnc
    exact ⟨insert v S, insert_subset hv (hS.trans hRT),
      indep_insert_of_nonneighbors hI (hS.trans hR)⟩

private theorem degree_induce_eq_card_neighborsIn (v : (T : Set (Fin n))) :
    (G.induce (T : Set (Fin n))).degree v = (neighborsIn G T v).card := by
  have hc := congrArg Finset.card (G.map_neighborFinset_induce v)
  simp at hc
  unfold neighborsIn
  convert! hc using 1
  exact congrArg (@SimpleGraph.degree _ (G.induce (T : Set (Fin n))) v)
    (Subsingleton.elim _ _)

private theorem triangleFree_nine_has_indep_four
    (hT : T.card = 9) (h : G.CliqueFreeOn (T : Set (Fin n)) 3) :
    ∃ S ⊆ T, G.IsNIndepSet 4 S := by
  by_contra hn
  have hdegree (v : Fin n) (hv : v ∈ T) : (neighborsIn G T v).card = 3 := by
    by_cases hbig : 4 ≤ (neighborsIn G T v).card
    · obtain ⟨S, hS, hc⟩ := exists_subset_card_eq hbig
      exact (hn ⟨S, hS.trans inter_subset_right,
        (indep_of_triangleFree_neighbors h hv).mono hS, hc⟩).elim
    have hlo : 3 ≤ (neighborsIn G T v).card := by
      by_contra! hsmall
      have hcard := card_neighborsIn_add_card_nonneighborsIn (G := G) hv
      have hsub : nonneighborsIn G T v ⊆ T := sdiff_subset
      obtain ⟨S, hS, hI⟩ := triangleFree_six_has_indep_three
        (by omega : 6 ≤ (nonneighborsIn G T v).card)
        (fun _ hR hc => h (hR.trans hsub) hc)
      exact hn ⟨insert v S, insert_subset hv (hS.trans hsub),
        indep_insert_of_nonneighbors hI hS⟩
    omega
  let H := G.induce (T : Set (Fin n))
  have hsum : ∑ v, H.degree v = 27 := by
    calc
      _ = ∑ _v : (T : Set (Fin n)), 3 := by
        apply Finset.sum_congr rfl
        intro v _
        exact (degree_induce_eq_card_neighborsIn v).trans (hdegree v v.2)
      _ = 27 := by simp [hT]
  have hsumEven := H.sum_degrees_eq_twice_card_edges
  omega

omit [DecidableRel G.Adj] in
private theorem card_lt_of_no_free_subset {k : ℕ}
    (h : ¬ ∃ S ⊆ T, IsFree G S ∧ S.card = k) (hST : S ⊆ T) (hS : IsFree G S) :
    S.card < k := by
  by_contra! hcard
  obtain ⟨U, hUS, hUcard⟩ := exists_subset_card_eq hcard
  exact h ⟨U, hUS.trans hST, hS.mono hUS, hUcard⟩

private theorem extend_from_clique {Q : Finset (Fin n)} {q r m l : ℕ}
    (hQ : G.IsNClique q Q) (hQT : Q ⊆ T) (hq : 0 < q)
    (hdegree : ∀ v ∈ Q, (neighborsIn G T v).card ≤ q - 1 + r)
    (hsize : q + (q - 1) * r + m ≤ T.card)
    (hres : ∀ R : Finset (Fin n), m ≤ R.card → ∃ S ⊆ R, IsFree G S ∧ S.card = l) :
    ∃ S ⊆ T, IsFree G S ∧ S.card = q - 1 + l := by
  obtain ⟨x, hx⟩ := card_pos.mp (hQ.2.symm ▸ hq)
  let W := Q.erase x
  let outside := fun v => neighborsIn G T v \ Q
  let B := W.biUnion outside
  let R := T \ (Q ∪ B)
  have hWQ : W ⊆ Q := erase_subset _ _
  have hWcard : W.card = q - 1 := by rw [card_erase_of_mem hx, hQ.2]
  have hout v (hv : v ∈ W) : (outside v).card ≤ r := by
    have hvQ := hWQ hv
    have hsub : Q.erase v ⊆ neighborsIn G T v ∩ Q := by
      intro w hw
      have hwQ := mem_of_mem_erase hw
      exact mem_inter.mpr ⟨mem_inter.mpr ⟨(mem_neighborFinset _ _ _).mpr
        (hQ.1 hvQ hwQ (ne_of_mem_erase hw).symm), hQT hwQ⟩, hwQ⟩
    have hc := card_le_card hsub
    rw [card_erase_of_mem hvQ, hQ.2, inter_comm] at hc
    have h := hdegree v hvQ
    change (neighborsIn G T v \ Q).card ≤ r
    rw [card_sdiff]
    omega
  have hB : B.card ≤ (q - 1) * r := by
    calc
      _ ≤ ∑ v ∈ W, (outside v).card := card_biUnion_le
      _ ≤ ∑ _v ∈ W, r := sum_le_sum hout
      _ = _ := by simp [hWcard]
  have hR : m ≤ R.card := by
    have hc := card_union_add_card_inter Q B
    have hd := card_sdiff_add_card_inter T (Q ∪ B)
    have hi : (T ∩ (Q ∪ B)).card ≤ (Q ∪ B).card := card_le_card inter_subset_right
    rw [hQ.2] at hc
    change m ≤ (T \ (Q ∪ B)).card
    omega
  obtain ⟨S, hSR, hS, hcard⟩ := hres R hR
  have hWT : W ⊆ T := hWQ.trans hQT
  have hST : S ⊆ T := hSR.trans sdiff_subset
  have hWN : W ⊆ G.neighborFinset x := by
    intro v hv
    exact (mem_neighborFinset _ _ _).mpr
      (hQ.1 hx (hWQ hv) (ne_of_mem_erase hv).symm)
  have hanti : ∀ v ∈ W, ∀ w ∈ S, ¬ G.Adj v w := by
    intro v hv w hw hadj
    have hwR := mem_sdiff.mp (hSR hw)
    have hwQ := fun hwQ => hwR.2 (mem_union_left _ hwQ)
    have hwB : w ∈ B := mem_biUnion.mpr
      ⟨v, hv, mem_sdiff.mpr ⟨mem_inter.mpr ⟨(mem_neighborFinset _ _ _).mpr hadj, hwR.1⟩, hwQ⟩⟩
    exact hwR.2 (mem_union_right _ hwB)
  have hd : Disjoint W S := Finset.disjoint_left.mpr
    (fun _ hv hs => (mem_sdiff.mp (hSR hs)).2 (mem_union_left _ (hWQ hv)))
  exact ⟨W ∪ S, union_subset hWT hST, free_union ((neighborFinset_free G x).mono hWN) hS hanti,
    by rw [card_union_of_disjoint hd, hWcard, hcard]⟩

/-- Any nine vertices of an ambient graph contain a free four-set. -/
theorem free_four_of_nine (hT : 9 ≤ T.card) :
    ∃ S ⊆ T, IsFree G S ∧ S.card = 4 := by
  obtain ⟨U, hUT, hU⟩ := exists_subset_card_eq hT
  suffices ∃ S ⊆ U, IsFree G S ∧ S.card = 4 by
    obtain ⟨S, hSU, hS, hc⟩ := this
    exact ⟨S, hSU.trans hUT, hS, hc⟩
  by_contra hn
  by_cases htri : G.CliqueFreeOn (U : Set (Fin n)) 3
  · obtain ⟨S, hSU, hi, hc⟩ := triangleFree_nine_has_indep_four hU htri
    exact hn ⟨S, hSU, free_of_indep hi, hc⟩
  · unfold SimpleGraph.CliqueFreeOn at htri
    push Not at htri
    obtain ⟨Q, hQU, hQ⟩ := htri
    apply hn
    refine extend_from_clique hQ hQU (by decide) ?_ (by omega) (m := 3) (r := 1) (l := 2) ?_
    · intro v _
      have hd := card_lt_of_no_free_subset hn
        (S := neighborsIn G U v) inter_subset_right
        ((neighborFinset_free G v).mono inter_subset_left)
      omega
    · intro R hR
      exact free_pair hR

private theorem extend_free_by_center {v : Fin n} {k : ℕ} (hv : v ∈ T)
    (hS : IsFree G S) (hSR : S ⊆ nonneighborsIn G T v) (hc : S.card = k) :
    ∃ U ⊆ T, IsFree G U ∧ U.card = k + 1 := by
  have hvS : v ∉ S := fun hvS => (nonneighborsIn_spec (hSR hvS)).2.1 rfl
  have hvfree : IsFree G {v} := free_of_indep (by simp [isIndepSet_iff])
  have hanti : ∀ x ∈ ({v} : Finset (Fin n)), ∀ w ∈ S, ¬ G.Adj x w := by
    intro x hx w hw
    rw [mem_singleton.mp hx]
    exact (nonneighborsIn_spec (hSR hw)).2.2
  exact ⟨insert v S, insert_subset hv (hSR.trans sdiff_subset),
    by simpa using free_union hvfree hS hanti, by rw [card_insert_of_notMem hvS, hc]⟩

/-- Any fourteen vertices of an ambient graph contain a free five-set. -/
theorem free_five_of_fourteen (hT : 14 ≤ T.card) :
    ∃ S ⊆ T, IsFree G S ∧ S.card = 5 := by
  by_contra hn
  obtain ⟨v, hv⟩ := card_pos.mp (by omega : 0 < T.card)
  have hd := card_lt_of_no_free_subset hn
    (S := neighborsIn G T v) inter_subset_right
    ((neighborFinset_free G v).mono inter_subset_left)
  have hcard := card_neighborsIn_add_card_nonneighborsIn (G := G) hv
  obtain ⟨S, hSR, hS, hc⟩ := free_four_of_nine (G := G)
    (by omega : 9 ≤ (nonneighborsIn G T v).card)
  exact hn (extend_free_by_center hv hS hSR hc)

/-- The triangle-containing case at order eighteen needs no Ramsey assumption. -/
theorem free_six_of_eighteen_of_triangle {Q : Finset (Fin n)} (hT : 18 ≤ T.card)
    (hQ : G.IsNClique 3 Q) (hQT : Q ⊆ T) :
    ∃ S ⊆ T, IsFree G S ∧ S.card = 6 := by
  by_contra hn
  apply hn
  refine extend_from_clique hQ hQT (q := 3) (r := 3) (m := 9) (l := 4)
    (by decide) ?_ (by simpa using hT) (fun _ hR => free_four_of_nine hR)
  intro v _
  have hd := card_lt_of_no_free_subset hn
    (S := neighborsIn G T v) inter_subset_right
    ((neighborFinset_free G v).mono inter_subset_left)
  omega

/-- The remaining case at order eighteen uses the triangle-free Ramsey bound. -/
theorem free_six_of_eighteen
    (hRamsey : ∀ R : Finset (Fin n), R.card = 18 →
      G.CliqueFreeOn (R : Set (Fin n)) 3 → ∃ S ⊆ R, G.IsNIndepSet 6 S)
    (hT : 18 ≤ T.card) : ∃ S ⊆ T, IsFree G S ∧ S.card = 6 := by
  obtain ⟨R, hRT, hcard⟩ := exists_subset_card_eq hT
  by_cases htri : G.CliqueFreeOn (R : Set (Fin n)) 3
  · obtain ⟨S, hSR, hi, hc⟩ := hRamsey R hcard htri
    exact ⟨S, hSR.trans hRT, free_of_indep hi, hc⟩
  · unfold SimpleGraph.CliqueFreeOn at htri
    push Not at htri
    obtain ⟨Q, hQR, hQ⟩ := htri
    exact free_six_of_eighteen_of_triangle hT hQ (hQR.trans hRT)

/-- Given the triangle-free order-eighteen bound, twenty-five vertices yield seven. -/
theorem free_seven_of_twenty_five
    (hRamsey : ∀ R : Finset (Fin n), R.card = 18 →
      G.CliqueFreeOn (R : Set (Fin n)) 3 → ∃ S ⊆ R, G.IsNIndepSet 6 S)
    (hT : 25 ≤ T.card) : ∃ S ⊆ T, IsFree G S ∧ S.card = 7 := by
  by_contra hn
  obtain ⟨v, hv⟩ := card_pos.mp (by omega : 0 < T.card)
  have hd := card_lt_of_no_free_subset hn
    (S := neighborsIn G T v) inter_subset_right
    ((neighborFinset_free G v).mono inter_subset_left)
  have hc := card_neighborsIn_add_card_nonneighborsIn (G := G) hv
  obtain ⟨S, hSR, hS, hcard⟩ := free_six_of_eighteen hRamsey
    (by omega : 18 ≤ (nonneighborsIn G T v).card)
  exact hn (extend_free_by_center hv hS hSR hcard)

/-- The free-set lower bound six at order nineteen, including in induced subsets. -/
theorem free_six_of_nineteen (hT : 19 ≤ T.card) :
    ∃ S ⊆ T, IsFree G S ∧ S.card = 6 := by
  obtain ⟨U, hUT, hU⟩ := exists_subset_card_eq hT
  suffices ∃ S ⊆ U, IsFree G S ∧ S.card = 6 by
    obtain ⟨S, hSU, hS, hc⟩ := this
    exact ⟨S, hSU.trans hUT, hS, hc⟩
  by_contra hn
  have hdeg (v : Fin n) (hv : v ∈ U) : (neighborsIn G U v).card = 5 := by
    have hd := card_lt_of_no_free_subset hn
      (S := neighborsIn G U v) inter_subset_right
      ((neighborFinset_free G v).mono inter_subset_left)
    have hlow : 5 ≤ (neighborsIn G U v).card := by
      by_contra! hlo
      have hc := card_neighborsIn_add_card_nonneighborsIn (G := G) hv
      obtain ⟨S, hSR, hS, hcard⟩ := free_five_of_fourteen (G := G)
        (by omega : 14 ≤ (nonneighborsIn G U v).card)
      exact hn (extend_free_by_center hv hS hSR hcard)
    omega
  let H := G.induce (U : Set (Fin n))
  have hsum : ∑ v, H.degree v = 95 := by
    calc
      _ = ∑ _v : (U : Set (Fin n)), 5 := by
        apply Finset.sum_congr rfl
        intro v _
        exact (degree_induce_eq_card_neighborsIn v).trans (hdeg v v.2)
      _ = 95 := by simp [hU]
  have hsumEven := H.sum_degrees_eq_twice_card_edges
  omega

/-- Any twenty-six vertices contain a free seven-set. -/
theorem free_seven_of_twenty_six (hT : 26 ≤ T.card) :
    ∃ S ⊆ T, IsFree G S ∧ S.card = 7 := by
  by_contra hn
  obtain ⟨v, hv⟩ := card_pos.mp (by omega : 0 < T.card)
  have hd := card_lt_of_no_free_subset hn
    (S := neighborsIn G T v) inter_subset_right
    ((neighborFinset_free G v).mono inter_subset_left)
  have hc := card_neighborsIn_add_card_nonneighborsIn (G := G) hv
  obtain ⟨S, hSR, hS, hcard⟩ := free_six_of_nineteen (G := G)
    (by omega : 19 ≤ (nonneighborsIn G T v).card)
  exact hn (extend_free_by_center hv hS hSR hcard)

/-- An order-41 candidate with no free ten-set is (K₆)-free. -/
theorem order41_cliqueFree_six (G : SimpleGraph (Fin 41)) [DecidableRel G.Adj]
    (h : ¬ ∃ S, IsFree G S ∧ S.card = 10) : G.CliqueFree 6 := by
  intro Q hQ
  apply h
  have hdeg (v : Fin 41) : (neighborsIn G univ v).card ≤ 9 := by
    simpa [neighborsIn, card_neighborFinset_eq_degree] using
      Nat.le_of_lt_succ (degree_lt_of_no_free G h v)
  obtain ⟨S, _, hS, hc⟩ := extend_from_clique (G := G) (T := univ)
    (q := 6) (r := 4) (m := 14) (l := 5)
    hQ (subset_univ _) (by decide) (fun v _ => hdeg v) (by decide)
    (fun _ hR => free_five_of_fourteen hR)
  exact ⟨S, hS, hc⟩

end DecidableAdj

/-- Independent vertices that are individually free to add can be added together. -/
theorem free_union_of_indep_insertions (hS : IsFree G S) (hU : G.IsIndepSet (U : Set (Fin n)))
    (hadd : ∀ x ∈ U, IsFree G (insert x S)) : IsFree G (S ∪ U) := by
  intro C hC hsub
  obtain ⟨x, hxC, hxS⟩ := Finset.not_subset.mp (hS hC)
  have hxU := (Finset.mem_union.mp (hsub hxC)).resolve_left hxS
  apply hadd x hxU hC
  intro y hy
  by_cases hyS : y ∈ S
  · exact mem_insert_of_mem hyS
  have hyU := (Finset.mem_union.mp (hsub hy)).resolve_left hyS
  have hxy : x = y := by
    by_contra hne
    exact hU hxU hyU hne (hC.1.1 hxC hy hne)
  exact hxy ▸ mem_insert_self x S

/-- Two distinct individually admissible extensions of a free eight-set must be adjacent. -/
theorem adj_of_no_free_ten_of_two_insertions
    (h : ¬ ∃ T, IsFree G T ∧ T.card = 10)
    (hS : IsFree G S) (hc : S.card = 8)
    {x y : Fin n} (hx : x ∉ S) (hy : y ∉ S) (hxy : x ≠ y)
    (haddx : IsFree G (insert x S)) (haddy : IsFree G (insert y S)) : G.Adj x y := by
  by_contra hn
  have hI : G.IsIndepSet ↑({x, y} : Finset (Fin n)) := by
    rw [coe_insert, coe_singleton, isIndepSet_iff]
    intro a ha b hb hab
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at ha hb
    rcases ha with rfl | rfl <;> rcases hb with rfl | rfl
    · exact (hab rfl).elim
    · exact hn
    · exact fun hadj => hn hadj.symm
    · exact (hab rfl).elim
  have hF := free_union_of_indep_insertions hS hI (fun v hv => by
    simp only [mem_insert, mem_singleton] at hv
    rcases hv with rfl | rfl
    · exact haddx
    · exact haddy)
  have hu : S ∪ {x, y} = insert x (insert y S) := by ext v; simp
  apply h ⟨_, hF, ?_⟩
  rw [hu, card_insert_of_notMem (by simp [hxy, hx]), card_insert_of_notMem hy, hc]

/-- Each exterior vertex of a degree-nine neighborhood has a private maximal clique. -/
theorem degree_nine_has_private_clique [DecidableRel G.Adj]
    (h : ¬ ∃ T, IsFree G T ∧ T.card = 10)
    {v x : Fin n} (hd : G.degree v = 9) (hx : x ∉ G.neighborFinset v) :
    ∃ C, G.IsBigMaximalClique C ∧ x ∈ C ∧ C.erase x ⊆ G.neighborFinset v := by
  have hf : ¬ IsFree G (insert x (G.neighborFinset v)) := by
    intro hf
    exact h ⟨_, hf, by rw [card_insert_of_notMem hx, card_neighborFinset_eq_degree, hd]⟩
  unfold IsFree at hf
  push Not at hf
  obtain ⟨C, hC, hsub⟩ := hf
  have hxC : x ∈ C := by
    by_contra hn
    apply neighborFinset_free G v hC
    intro y hy
    exact (mem_insert.mp (hsub hy)).resolve_left (ne_of_mem_of_not_mem hy hn)
  exact ⟨C, hC, hxC, fun y hy =>
    (mem_insert.mp (hsub (mem_of_mem_erase hy))).resolve_left (ne_of_mem_erase hy)⟩

/-- A sole attachment to a saturated free set is a globally maximal edge. -/
theorem sole_attachment_maximal (hNo : ¬ ∃ T, IsFree G T ∧ T.card = S.card + 1)
    (hS : IsFree G S) {x a : Fin n} (hx : x ∉ S)
    (hUnique : ∀ w ∈ S, G.Adj x w → w = a) : G.IsBigMaximalClique {x, a} := by
  have h : ¬ IsFree G (insert x S) :=
    fun hf => hNo ⟨_, hf, card_insert_of_notMem hx⟩
  unfold IsFree at h
  push Not at h
  obtain ⟨C, hC, hsub⟩ := h
  have hxC : x ∈ C := by
    by_contra hn
    apply hS hC
    intro w hw
    exact (mem_insert.mp (hsub hw)).resolve_left (ne_of_mem_of_not_mem hw hn)
  have hp : C ⊆ {x, a} := by
    intro w hw
    rcases mem_insert.mp (hsub hw) with rfl | hwS
    · exact mem_insert_self _ _
    · have hn : x ≠ w := fun he => hx (he ▸ hwS)
      have he := hUnique w hwS (hC.1.1 hxC hw hn)
      simp [he]
  have hcard : ({x, a} : Finset (Fin n)).card ≤ C.card := by
    have h2 := hC.2
    have hp := card_insert_le (s := ({a} : Finset (Fin n))) (a := x)
    simp only [card_singleton] at hp
    omega
  rwa [eq_of_subset_of_card_le hp hcard] at hC

/-- Two different exterior vertices cannot use the same sole attachment. -/
theorem sole_attachments_injective (hNo : ¬ ∃ T, IsFree G T ∧ T.card = S.card + 1)
    (hS : IsFree G S) {x y a : Fin n} (hx : x ∉ S) (hy : y ∉ S) (ha : a ∈ S)
    (hya : G.Adj y a)
    (hUx : ∀ w ∈ S, G.Adj x w → w = a)
    (hUy : ∀ w ∈ S, G.Adj y w → w = a) : x = y := by
  by_contra hxy
  have hnot : ¬ G.Adj x y := by
    intro hadj
    have hC := sole_attachment_maximal hNo hS hx hUx
    have hI : G.IsClique (↑(insert y ({x, a} : Finset (Fin n))) : Set (Fin n)) := by
      rw [coe_insert]
      apply hC.1.1.insert
      intro w hw _
      simp only [coe_insert, coe_singleton, Set.mem_insert_iff, Set.mem_singleton_iff] at hw
      rcases hw with rfl | rfl
      · exact hadj.symm
      · exact hya
    have hyC := hC.1.le_of_ge hI (subset_insert _ _) (mem_insert_self _ _)
    exact (mem_insert.mp hyC).elim (fun h => hxy h.symm)
      (fun h => hy ((mem_singleton.mp h).symm ▸ ha))
  have hIndep : G.IsIndepSet ↑({x,y} : Finset (Fin n)) := by
    rw [coe_insert, coe_singleton, isIndepSet_iff]
    intro a ha b hb hab
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at ha hb
    rcases ha with rfl | rfl <;> rcases hb with rfl | rfl
    · exact (hab rfl).elim
    · exact hnot
    · exact fun hedge => hnot hedge.symm
    · exact (hab rfl).elim
  have hsep : ∀ v ∈ S.erase a, ∀ w ∈ ({x, y} : Finset (Fin n)), ¬ G.Adj v w := by
    intro v hv w hw hadj
    have hvneq : v ≠ a := ne_of_mem_erase hv
    have hvS := mem_of_mem_erase hv
    simp only [mem_insert, mem_singleton] at hw
    rcases hw with hwx | hwy
    · rw [hwx] at hadj
      exact hvneq (hUx v hvS hadj.symm)
    · rw [hwy] at hadj
      exact hvneq (hUy v hvS hadj.symm)
  have hdisj : Disjoint (S.erase a) ({x, y} : Finset (Fin n)) := by
    apply Finset.disjoint_left.mpr
    intro w hw hh
    simp only [mem_insert, mem_singleton] at hh
    rcases hh with rfl | rfl
    · exact hx (mem_of_mem_erase hw)
    · exact hy (mem_of_mem_erase hw)
  apply hNo ⟨_, free_union (hS.mono (erase_subset _ _)) (free_of_indep hIndep) hsep, ?_⟩
  rw [card_union_of_disjoint hdisj, card_erase_of_mem ha, card_pair hxy]
  have hpos := card_pos.mpr ⟨a, ha⟩
  omega


/-- Exterior vertices sharing a neighbor and attaching to a saturated free set only
through `H` number at most `H.card`. -/
theorem common_neighbor_attachment_card_le [DecidableRel G.Adj]
    (hNo : ¬ ∃ U, IsFree G U ∧ U.card = S.card + 1)
    (hS : IsFree G S) {H : Finset (Fin n)} {a : Fin n} (hH : H ⊆ S)
    (hT : T ⊆ G.neighborFinset a) (hdis : Disjoint S T)
    (hsep : ∀ v ∈ S \ H, ∀ w ∈ T, ¬ G.Adj v w) :
    T.card ≤ H.card := by
  have hfree := free_union (hS.mono sdiff_subset) ((neighborFinset_free G a).mono hT) hsep
  have hd : Disjoint (S \ H) T := hdis.mono_left sdiff_subset
  by_contra! hc
  have hlarge : S.card + 1 ≤ ((S \ H) ∪ T).card := by
    rw [card_union_of_disjoint hd]
    have hremoved := card_sdiff_add_card_eq_card hH
    omega
  obtain ⟨U, hU, hcard⟩ := exists_subset_card_eq hlarge
  exact hNo ⟨U, hfree.mono hU, hcard⟩


/-- An exterior vertex adjacent to a marked clique has a maximal edge into any
independent set anticomplete to that clique at the no-free-set threshold. -/
theorem lone_attachment_to_independent_of_clique [DecidableRel G.Adj]
    {Q : Finset (Fin n)} {i w : Fin n}
    (hNo : ¬ ∃ U, IsFree G U ∧ U.card = S.card + Q.card)
    (hS : G.IsIndepSet (S : Set (Fin n))) (hQ : G.IsClique (Q : Set (Fin n)))
    (hi : i ∈ Q) (hw : w ∉ S ∪ Q) (hwi : G.Adj w i)
    (hdis : Disjoint S Q) (hsep : ∀ a ∈ S, ∀ b ∈ Q, ¬ G.Adj a b) :
    ∃ s ∈ S, G.IsBigMaximalClique {w, s} := by
  let U := insert w (S ∪ Q.erase i)
  have hUcard : U.card = S.card + Q.card := by
    have hd : Disjoint S (Q.erase i) := hdis.mono_right (erase_subset _ _)
    have hwu : w ∉ S ∪ Q.erase i := fun h => hw (union_subset_union_right
      (erase_subset i Q) h)
    change (insert w (S ∪ Q.erase i)).card = _
    rw [card_insert_of_notMem hwu, card_union_of_disjoint hd, card_erase_of_mem hi]
    have hpos := card_pos.mpr ⟨i, hi⟩
    omega
  have hU : ¬ IsFree G U := fun h => hNo ⟨U, h, hUcard⟩
  unfold IsFree at hU
  push Not at hU
  obtain ⟨C, hC, hCU⟩ := hU
  have hiS : i ∉ S := fun h => Finset.disjoint_left.mp hdis h hi
  have hwi' : w ≠ i := fun eq => hw (mem_union_right S (eq ▸ hi))
  have hiC : i ∉ C := by
    intro hic
    rcases mem_insert.mp (hCU hic) with he | he
    · exact hwi' he.symm
    · exact (mem_union.mp he).elim hiS (notMem_erase i Q)
  have hsC : ∃ s ∈ C, s ∈ S := by
    by_contra! hn
    have hclique : G.IsClique (↑(insert i C) : Set (Fin n)) := by
      rw [coe_insert]
      apply hC.1.1.insert
      intro a hac _
      rcases mem_insert.mp (hCU hac) with rfl | ha
      · exact hwi.symm
      · obtain haQ := (mem_union.mp ha).resolve_left (hn a hac)
        exact hQ hi (mem_of_mem_erase haQ) (ne_of_mem_erase haQ).symm
    exact hiC (hC.1.le_of_ge hclique (subset_insert _ _) (mem_insert_self _ _))
  obtain ⟨s, hsC, hsS⟩ := hsC
  have hsmall : C ⊆ {w, s} := by
    intro a ha
    rcases mem_insert.mp (hCU ha) with rfl | hu
    · simp
    rcases mem_union.mp hu with haS | haQ
    · by_cases h : a = s
      · simp [h]
      · exact False.elim (hS haS hsS h (hC.1.1 ha hsC h))
    · have hne : s ≠ a := fun h => Finset.disjoint_left.mp hdis hsS
        (h ▸ mem_of_mem_erase haQ)
      exact False.elim (hsep s hsS a (mem_of_mem_erase haQ) (hC.1.1 hsC ha hne))
  have hcard : ({w, s} : Finset (Fin n)).card ≤ C.card := by
    have htwo := hC.2
    have hpair := card_insert_le (s := ({s} : Finset (Fin n))) (a := w)
    simp only [card_singleton] at hpair
    omega
  exact ⟨s, hsS, eq_of_subset_of_card_le hsmall hcard ▸ hC⟩


/-- Adding selected neighbors of an anchor preserves freeness when each
original vertex either sees the anchor or misses all selected neighbors. -/
theorem free_union_anchor_support [DecidableRel G.Adj]
    {P : Finset (Fin n)} {i : Fin n}
    (hS : IsFree G S) (hP : P ⊆ G.neighborFinset i)
    (hs : ∀ x ∈ S, G.Adj x i ∨ ∀ q ∈ P, ¬ G.Adj x q) :
    IsFree G (S ∪ P) := by
  intro C hC hsubset
  obtain ⟨q, hqC, hqS⟩ := not_subset.mp (hS hC)
  have hq : q ∈ P := (mem_union.mp (hsubset hqC)).resolve_left hqS
  apply neighborFinset_free G i hC
  intro x hxC
  rcases mem_union.mp (hsubset hxC) with hxS | hxP
  · apply (G.mem_neighborFinset i x).mpr
    rcases hs x hxS with hxi | hnone
    · exact hxi.symm
    · have hne : x ≠ q := fun eq => hqS (eq ▸ hxS)
      exact False.elim (hnone q hq (hC.1.1 hxC hqC hne))
  · exact hP hxP

/-- A free set supported by an omitted anchor or anticomplete to the marked
clique can be enlarged by all the other anchors. -/
theorem free_union_erase_anchor [DecidableRel G.Adj]
    {Q : Finset (Fin n)} {i : Fin n}
    (hS : IsFree G S) (hQ : G.IsClique (Q : Set (Fin n))) (hi : i ∈ Q)
    (hs : ∀ x ∈ S, G.Adj x i ∨ ∀ q ∈ Q, ¬ G.Adj x q) :
    IsFree G (S ∪ Q.erase i) := by
  apply free_union_anchor_support hS
  · intro x hx
    exact (G.mem_neighborFinset i x).mpr
      (hQ hi (mem_of_mem_erase hx) (ne_of_mem_erase hx).symm)
  · intro x hx
    exact (hs x hx).imp id (fun h q hq => h q (mem_of_mem_erase hq))


/-- A nonfree union of two independent sets contains a globally maximal
edge crossing between the sets. -/
theorem lone_crossing_of_nonfree_union_indep
    (hS : G.IsIndepSet (S : Set (Fin n))) (hT : G.IsIndepSet (T : Set (Fin n)))
    (h : ¬ IsFree G (S ∪ T)) :
    ∃ s ∈ S, ∃ t ∈ T, G.IsBigMaximalClique {s, t} := by
  unfold IsFree at h
  push Not at h
  obtain ⟨C, hC, hsubset⟩ := h
  obtain ⟨s, hsC, hsT⟩ := not_subset.mp (free_of_indep hT hC)
  obtain ⟨t, htC, htS⟩ := not_subset.mp (free_of_indep hS hC)
  have hs : s ∈ S := (mem_union.mp (hsubset hsC)).resolve_right hsT
  have ht : t ∈ T := (mem_union.mp (hsubset htC)).resolve_left htS
  have hsmall : C ⊆ {s, t} := by
    intro a ha
    rcases mem_union.mp (hsubset ha) with haS | haT
    · by_cases he : a = s
      · simp [he]
      · exact False.elim (hS haS hs he (hC.1.1 ha hsC he))
    · by_cases he : a = t
      · simp [he]
      · exact False.elim (hT haT ht he (hC.1.1 ha htC he))
  have hcard : ({s, t} : Finset (Fin n)).card ≤ C.card := by
    have htwo := hC.2
    have hc := card_insert_le (s := ({t} : Finset (Fin n))) (a := s)
    simp only [card_singleton] at hc
    omega
  exact ⟨s, hs, t, ht, eq_of_subset_of_card_le hsmall hcard ▸ hC⟩


/-- Two users of a shared slot must have a crossing edge to the other
owner when a six-vertex free remainder can absorb a free four-set.
The cardinality hypothesis is stated for an arbitrary free remainder. -/
theorem cross_edge_of_shared_slot_and_free_remainder [DecidableRel G.Adj]
    {x y v w a : Fin n}
    (hNo : ¬ ∃ U, IsFree G U ∧ U.card = T.card + 4)
    (hT : IsFree G T)
    (hxa : G.Adj a x) (hya : G.Adj a y) (hvw : ¬ G.Adj v w)
    (hxy : x ≠ y) (hvwne : v ≠ w)
    (hpair : Disjoint ({x, y} : Finset (Fin n)) {v, w})
    (hdis : Disjoint (({x, y} : Finset (Fin n)) ∪ {v, w}) T)
    (hsep : ∀ p ∈ (({x, y} : Finset (Fin n)) ∪ {v, w}), ∀ q ∈ T, ¬ G.Adj p q)
    (hxv : ¬ G.Adj x v) (hyw : ¬ G.Adj y w) :
    G.Adj x w ∨ G.Adj y v := by
  by_contra! hh
  obtain ⟨hxw, hyv⟩ := hh
  have hleft : IsFree G ({x, y} : Finset (Fin n)) := by
    apply (neighborFinset_free G a).mono
    intro z hz
    rcases mem_insert.mp hz with rfl | hz
    · exact (G.mem_neighborFinset a _).mpr hxa
    · obtain rfl := mem_singleton.mp hz
      exact (G.mem_neighborFinset a _).mpr hya
  have hright : IsFree G ({v, w} : Finset (Fin n)) := by
    apply free_of_indep
    rw [coe_insert, coe_singleton, isIndepSet_iff]
    intro p hp q hq hpq
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hp hq
    rcases hp with rfl | rfl <;> rcases hq with rfl | rfl
    · exact (hpq rfl).elim
    · exact hvw
    · exact fun h => hvw h.symm
    · exact (hpq rfl).elim
  have hfour : IsFree G (({x, y} : Finset (Fin n)) ∪ {v, w}) := by
    apply free_union hleft hright
    intro p hp q hq
    simp only [mem_insert, mem_singleton] at hp hq
    rcases hp with rfl | rfl <;> rcases hq with rfl | rfl
    · exact hxv
    · exact hxw
    · exact hyv
    · exact hyw
  apply hNo ⟨_, free_union hfour hT hsep, ?_⟩
  rw [card_union_of_disjoint hdis, card_union_of_disjoint hpair, card_pair hxy, card_pair hvwne]
  omega


/-- Individually admissible insertions can be made simultaneously if the
inserted set is free and no original vertex sees two inserted vertices. -/
theorem free_union_of_single_trace_insertions
    (hS : IsFree G S) (hP : IsFree G T)
    (hInsert : ∀ a ∈ T, IsFree G (insert a S))
    (hOne : ∀ z ∈ S, ∀ a ∈ T, ∀ b ∈ T, a ≠ b → ¬ (G.Adj z a ∧ G.Adj z b)) :
    IsFree G (S ∪ T) := by
  intro C hC hsubset
  obtain ⟨z, hzC, hzT⟩ := not_subset.mp (hP hC)
  have hzS := (mem_union.mp (hsubset hzC)).resolve_right hzT
  obtain ⟨a, haC, haS⟩ := not_subset.mp (hS hC)
  have haT := (mem_union.mp (hsubset haC)).resolve_left haS
  obtain ⟨b, hbC, hbInsert⟩ := not_subset.mp (hInsert a haT hC)
  have hbT := (mem_union.mp (hsubset hbC)).resolve_left
    (fun h => hbInsert (mem_insert_of_mem h))
  have hab : a ≠ b := fun h => hbInsert (h ▸ mem_insert_self a S)
  have hza : z ≠ a := fun h => hzT (h ▸ haT)
  have hzb : z ≠ b := fun h => hzT (h ▸ hbT)
  exact hOne z hzS a haT b hbT hab ⟨hC.1.1 hzC haC hza, hC.1.1 hzC hbC hzb⟩

/-- The degree deficit bounds simultaneous admissible insertions whenever the
inserted vertices form a free set and have disjoint traces into the original set. -/
theorem card_add_le_of_single_trace_insertions {k : ℕ}
    (hNo : ¬ ∃ F : Finset (Fin n), IsFree G F ∧ k ≤ F.card)
    (hS : IsFree G S) (hT : IsFree G T) (hDisj : Disjoint S T)
    (hInsert : ∀ a ∈ T, IsFree G (insert a S))
    (hOne : ∀ z ∈ S, ∀ a ∈ T, ∀ b ∈ T, a ≠ b → ¬ (G.Adj z a ∧ G.Adj z b)) :
    S.card + T.card < k := by
  by_contra! h
  exact hNo ⟨S ∪ T, free_union_of_single_trace_insertions hS hT hInsert hOne,
    by rwa [card_union_of_disjoint hDisj]⟩

/-- A set of admissible insertions with distinct sole neighbors can be
inserted simultaneously when the inserted set is free. -/
theorem card_add_le_of_distinct_sole_insertions {k : ℕ} {slot : Fin n → Fin n}
    (hNo : ¬ ∃ F : Finset (Fin n), IsFree G F ∧ k ≤ F.card)
    (hS : IsFree G S) (hT : IsFree G T) (hDisj : Disjoint S T)
    (hInsert : ∀ a ∈ T, IsFree G (insert a S))
    (hSole : ∀ a ∈ T, ∀ z ∈ S, G.Adj z a → z = slot a)
    (hDistinct : Set.InjOn slot (T : Set (Fin n))) :
    S.card + T.card < k := by
  refine card_add_le_of_single_trace_insertions hNo hS hT hDisj hInsert ?_
  intro z hz a ha b hb hab hadj
  exact hab (hDistinct ha hb ((hSole a ha z hz hadj.1).symm.trans (hSole b hb z hz hadj.2)))

/-- An exterior vertex with just one possible neighbor in a free set can be
inserted if its attachment edge extends to a triangle in the ambient graph. -/
theorem free_insert_of_sole_neighbor_extends
    {a s w : Fin n} (hS : IsFree G S) (ha : a ∉ S)
    (hSole : ∀ z ∈ S, G.Adj z a → z = s)
    (hwa : G.Adj w a) (hws : G.Adj w s) : IsFree G (insert a S) := by
  intro C hC hsub
  have haC : a ∈ C := by
    by_contra hn
    apply hS hC
    intro z hz
    exact (mem_insert.mp (hsub hz)).resolve_left (ne_of_mem_of_not_mem hz hn)
  have hwC : w ∈ C := by
    have hext : G.IsClique (↑(insert w C) : Set (Fin n)) := by
      rw [coe_insert]
      apply hC.1.1.insert
      intro z hz _
      rcases mem_insert.mp (hsub hz) with rfl | hzS
      · exact hwa
      · have hza : z ≠ a := ne_of_mem_of_not_mem hzS ha
        rw [hSole z hzS (hC.1.1 hz haC hza)]
        exact hws
    exact hC.1.le_of_ge hext (subset_insert _ _) (mem_insert_self w C)
  rcases mem_insert.mp (hsub hwC) with hwa' | hwS
  · exact G.irrefl (hwa' ▸ hwa)
  · have h := hSole w hwS hwa
    exact G.irrefl (h ▸ hws)

/-- The representative step of the shared-slot deficit argument, with the
individual insertions obtained from the actual triangle extenders. -/
theorem card_add_le_of_distinct_extended_sole_insertions {k : ℕ} {slot : Fin n → Fin n}
    (hNo : ¬ ∃ F : Finset (Fin n), IsFree G F ∧ k ≤ F.card)
    (hS : IsFree G S) (hT : IsFree G T) (hDisj : Disjoint S T)
    (hSole : ∀ a ∈ T, ∀ z ∈ S, G.Adj z a → z = slot a)
    (hExtend : ∀ a ∈ T, ∃ w, G.Adj w a ∧ G.Adj w (slot a))
    (hDistinct : Set.InjOn slot (T : Set (Fin n))) :
    S.card + T.card < k := by
  refine card_add_le_of_distinct_sole_insertions hNo hS hT hDisj ?_ hSole hDistinct
  intro a ha
  obtain ⟨w, hwa, hws⟩ := hExtend a ha
  exact free_insert_of_sole_neighbor_extends hS (disjoint_left.mp hDisj · ha)
    (hSole a ha) hwa hws

/-- The all-four correction in the shared-slot bound. The small-deficit
case is constrained by a proper selection of representatives. -/
theorem four_group_deficit_bound {groups deficit : ℕ}
    (hFour : groups ≤ 4) (hSmall : deficit ≤ 2 → groups ≤ deficit) :
    3 * groups ≤ 4 * deficit := by
  by_cases h : deficit ≤ 2
  · have := hSmall h
    omega
  · omega

/-- Four local attachment inequalities exceed the combined budget at 14 zero edges. -/
theorem fourteen_attachment_budget (x y : Fin 4 → ℕ)
    (hLocal : ∀ i, 45 ≤ y i + 2 * x i)
    (hCapacity : ∑ i, x i ≤ 89)
    (hDeficits : (∑ i, y i) + (∑ i, x i) ≤ 90) : False := by
  have h := Finset.sum_le_sum (s := (univ : Finset (Fin 4))) (fun i _ => hLocal i)
  simp only [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, sum_add_distrib,
    ← mul_sum] at h
  omega

end Erdos151
