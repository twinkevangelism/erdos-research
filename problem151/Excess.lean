import problem151.Order50
import problem151.Deletion
import Mathlib.Order.Minimal

/-! Trace excess and edge deletion constraints at a marked clique. -/

namespace Erdos151

open Finset SimpleGraph

variable {n b m k q : ℕ} {G : SimpleGraph (Fin n)} {Q : Finset (Fin n)}

/-- No single edge can be deleted with all free sets lifting. -/
def DeletionMinimal (G : SimpleGraph (Fin n)) : Prop :=
  ∀ x y, G.Adj x y → ¬ ∀ S, IsFree (G.deleteEdges {s(x, y)}) S → IsFree G S

/-- Pass to an edge-minimal spanning subgraph all of whose free sets
lift to G. In particular this transformation preserves any upper bound
on the maximum free size. -/
theorem exists_deletionMinimal (G : SimpleGraph (Fin n)) :
    ∃ F ≤ G, DeletionMinimal F ∧ ∀ S, IsFree F S → IsFree G S := by
  obtain ⟨F, hFG, hlift, hmin⟩ := exists_minimal_le_of_wellFoundedLT
    (fun L => ∀ S, IsFree L S → IsFree G S) G (fun _ h => h)
  refine ⟨F, hFG, ?_, hlift⟩
  intro x y hxy hdel
  have hle : F ≤ F.deleteEdges {s(x, y)} :=
    hmin (fun S hS => hlift S (hdel S hS)) (F.deleteEdges_le _)
  exact (deleteEdges_adj.mp (hle hxy)).2 (Set.mem_singleton _)

/-- For each anchor y, the exterior common neighborhoods with the other
anchors distinguish all of them, even when the marked clique is not maximum. -/
theorem DeletionMinimal.link_signatures_injective (h : DeletionMinimal G)
    (hQ : G.IsClique (Q : Set (Fin n))) {y : Fin n} (hy : y ∈ Q) :
    Set.InjOn (fun x => {w | w ∉ Q ∧ G.Adj y w ∧ G.Adj x w}) (Q.erase y : Finset (Fin n)) := by
  intro x hx z hz heq
  by_contra hxz
  obtain ⟨hxy, hxQ⟩ := mem_erase.mp hx
  obtain ⟨hzy, hzQ⟩ := mem_erase.mp hz
  have hxy' := hQ hxQ hy hxy
  apply h x y hxy'
  apply free_lift_deleteEdge_of_link_twins hxy' (hQ hxQ hzQ hxz) (hQ hy hzQ hzy.symm)
  intro w hyw hwx hwz
  by_cases hw : w ∈ Q
  · exact iff_of_true (hQ hw hxQ hwx) (hQ hw hzQ hwz)
  · have hi := Set.ext_iff.mp heq w
    simpa [hw, hyw, SimpleGraph.adj_comm] using hi

/-- In the absence of an exterior common neighbor, both opposite faces
have exterior extensions, and the two extensions must be distinct. -/
theorem DeletionMinimal.two_faces_of_uncovered_pair (h : DeletionMinimal G)
    (hQ : G.IsClique (Q : Set (Fin n))) (hs : 3 ≤ Q.card)
    {x y : Fin n} (hx : x ∈ Q) (hy : y ∈ Q) (hne : x ≠ y)
    (hcommon : ∀ w, G.Adj x w → G.Adj y w → w ∈ Q) :
    ∃ u v, u ∉ Q ∧ v ∉ Q ∧ u ≠ v ∧
      (∀ w ∈ Q.erase x, G.Adj u w) ∧ (∀ w ∈ Q.erase y, G.Adj v w) := by
  have hxy := hQ hx hy hne
  have hleft : ¬ ClosedFace G Q x := fun hc =>
    h x y hxy (free_lift_deleteEdge_of_closed_face hQ hs hx hy hne hcommon hc)
  have hright : ¬ ClosedFace G Q y := fun hc =>
    h y x hxy.symm (free_lift_deleteEdge_of_closed_face hQ hs hy hx hne.symm
      (fun w hw hxw => hcommon w hxw hw) hc)
  unfold ClosedFace at hleft hright
  push Not at hleft hright
  obtain ⟨u, hu, huQ⟩ := hleft
  obtain ⟨v, hv, hvQ⟩ := hright
  refine ⟨u, v, hu, hv, ?_, huQ, hvQ⟩
  rintro rfl
  exact hu (hcommon u (hvQ x (mem_erase.mpr ⟨hne, hx⟩)).symm
    (huQ y (mem_erase.mpr ⟨hne.symm, hy⟩)).symm)

/-- The sum over the exterior of the number of incidences beyond the
first. Natural subtraction charges zero to the zero fibre. -/
def traceExcess (G : SimpleGraph (Fin n)) [DecidableRel G.Adj] (Q : Finset (Fin n)) : ℕ :=
  ∑ w ∈ Qᶜ, ((G.neighborFinset w ∩ Q).card - 1)

private theorem incidence_identity [DecidableRel G.Adj] :
    n + traceExcess G Q = Q.card +
      (Qᶜ.filter fun w => (G.neighborFinset w ∩ Q).card = 0).card +
      ∑ i ∈ Q, (G.neighborFinset i \ Q).card := by
  have hswap : ∑ i ∈ Q, (G.neighborFinset i \ Q).card =
      ∑ w ∈ Qᶜ, (G.neighborFinset w ∩ Q).card := by
    calc
      _ = ∑ i ∈ Q, ∑ w ∈ Qᶜ, if G.Adj w i then 1 else 0 := by
        apply sum_congr rfl
        intro i _
        rw [← sum_filter, sum_const, smul_eq_mul, mul_one]
        apply congrArg Finset.card
        ext w
        simp [mem_neighborFinset, SimpleGraph.adj_comm, and_comm]
      _ = ∑ w ∈ Qᶜ, ∑ i ∈ Q, if G.Adj w i then 1 else 0 := sum_comm
      _ = _ := by
        apply sum_congr rfl
        intro w _
        rw [← sum_filter, sum_const, smul_eq_mul, mul_one]
        apply congrArg Finset.card
        ext i
        simp [mem_neighborFinset, and_comm]
  have hsum : Qᶜ.card + traceExcess G Q =
      (Qᶜ.filter fun w => (G.neighborFinset w ∩ Q).card = 0).card +
      ∑ w ∈ Qᶜ, (G.neighborFinset w ∩ Q).card := by
    unfold traceExcess
    have hz : (Qᶜ.filter fun w => (G.neighborFinset w ∩ Q).card = 0).card =
        ∑ w ∈ Qᶜ, if (G.neighborFinset w ∩ Q).card = 0 then 1 else 0 := by
      rw [← sum_filter, sum_const, smul_eq_mul, mul_one]
    have ho : Qᶜ.card = ∑ _w ∈ Qᶜ, 1 := by simp
    rw [hz, ho, ← sum_add_distrib, ← sum_add_distrib]
    apply sum_congr rfl
    intro w _
    split <;> omega
  rw [hswap]
  have hcard : Qᶜ.card + Q.card = n := by simp
  omega

/-- Bound the total excess from one full residual and the exterior
capacities of all the other anchors. -/
theorem trace_excess_upper [DecidableRel G.Adj]
    (h : ∀ F : SimpleGraph (Fin m), ∃ S, IsFree F S ∧ S.card = k)
    (hNo : ¬ ∃ T, IsFree G T ∧ T.card = b + 1)
    (hQ : G.IsNClique q Q) (hq : 0 < q) (htarget : b < k + (q - 1)) :
    n + traceExcess G Q < q + m + (q - 1) * (b + 1 - q) := by
  obtain ⟨i, hi⟩ := card_pos.mp (show 0 < Q.card by rwa [hQ.2])
  let Z := Qᶜ.filter fun w => (G.neighborFinset w ∩ Q).card = 0
  let B := fun j => G.neighborFinset j \ Q
  have hz (w : Fin n) (hw : w ∈ Z) : w ∉ Q ∧ ∀ v ∈ Q, ¬ G.Adj w v := by
    obtain ⟨hwQ, hc⟩ := mem_filter.mp hw
    refine ⟨mem_compl.mp hwQ, ?_⟩
    intro v hv hwv
    have hmem : v ∈ G.neighborFinset w ∩ Q :=
      mem_inter.mpr ⟨(G.mem_neighborFinset _ _).mpr hwv, hv⟩
    exact (card_pos.mpr ⟨v, hmem⟩).ne' hc
  have hdis : Disjoint Z (B i) := by
    apply Finset.disjoint_left.mpr
    intro w hw hwB
    exact (hz w hw).2 i hi ((G.mem_neighborFinset _ _).mp (mem_sdiff.mp hwB).1).symm
  have hr : Z.card + (B i).card < m := by
    rw [← card_union_of_disjoint hdis]
    by_contra! hlarge
    obtain ⟨S, hSR, hS, hc⟩ := free_subset_of_threshold (G := G) h hlarge
    have hsep : Disjoint S Q := by
      apply Finset.disjoint_left.mpr
      intro w hw
      rcases mem_union.mp (hSR hw) with hwZ | hwB
      · exact (hz w hwZ).1
      · exact (mem_sdiff.mp hwB).2
    have hsupport : ∀ x ∈ S, G.Adj x i ∨ ∀ v ∈ Q, ¬ G.Adj x v := by
      intro w hw
      rcases mem_union.mp (hSR hw) with hwZ | hwB
      · exact Or.inr (hz w hwZ).2
      · exact Or.inl ((G.mem_neighborFinset _ _).mp (mem_sdiff.mp hwB).1).symm
    have hsmall := full_support_card_le hNo hQ hi hsep hsupport hS
    omega
  have hout (j : Fin n) (hj : j ∈ Q.erase i) : (B j).card ≤ b + 1 - q := by
    have hjQ := mem_of_mem_erase hj
    have hsub : Q.erase j ⊆ G.neighborFinset j ∩ Q := by
      intro w hw
      have hwQ := mem_of_mem_erase hw
      exact mem_inter.mpr ⟨(G.mem_neighborFinset _ _).mpr
        (hQ.1 hjQ hwQ (ne_of_mem_erase hw).symm), hwQ⟩
    have hc := card_le_card hsub
    rw [card_erase_of_mem hjQ, hQ.2] at hc
    have hd := degree_lt_of_no_free G hNo j
    have he := card_sdiff_add_card_inter (G.neighborFinset j) Q
    rw [card_neighborFinset_eq_degree] at he
    unfold B
    omega
  have hsum : ∑ j ∈ Q.erase i, (B j).card ≤ (q - 1) * (b + 1 - q) := by
    calc
      _ ≤ ∑ _j ∈ Q.erase i, (b + 1 - q) := sum_le_sum hout
      _ = _ := by simp [card_erase_of_mem hi, hQ.2]
  have hid : n + traceExcess G Q = q + Z.card + ∑ j ∈ Q, (B j).card := by
    rw [← hQ.2]
    exact incidence_identity
  rw [← add_sum_erase Q (fun j => (B j).card) hi] at hid
  omega

/-- The numerical obstruction once a structural argument supplies
the lower bound of two excess incidences per anchor, less two. -/
theorem trace_excess_obstruction [DecidableRel G.Adj] {U : ℕ}
    (h : ∀ F : SimpleGraph (Fin (U + 1)), ∃ S, IsFree F S ∧ S.card = k)
    (hNo : ¬ ∃ T, IsFree G T ∧ T.card = b + 1)
    (hQ : G.IsNClique q Q) (hq : 2 ≤ q) (htarget : b < k + (q - 1))
    (hlower : 2 * q - 2 ≤ traceExcess G Q) :
    n + q - 2 ≤ U + (q - 1) * (b + 1 - q) := by
  have := trace_excess_upper h hNo hQ (by omega) htarget
  omega

section LowerBound

variable [DecidableRel G.Adj]

/-- Restrict the anchors to A while keeping the exterior of Q fixed. -/
private def cost (G : SimpleGraph (Fin n)) [DecidableRel G.Adj]
    (Q A : Finset (Fin n)) : ℕ :=
  ∑ w ∈ Qᶜ, ((G.neighborFinset w ∩ A).card - 1)

private def slots (G : SimpleGraph (Fin n)) [DecidableRel G.Adj]
    (Q A : Finset (Fin n)) (y : Fin n) : Finset (Fin n) :=
  Qᶜ.filter fun w => G.Adj w y ∧ ∃ x ∈ A, G.Adj w x

private theorem cost_insert {A : Finset (Fin n)} {y : Fin n} (hy : y ∉ A) :
    cost G Q (insert y A) = cost G Q A + (slots G Q A y).card := by
  unfold cost slots
  have hcount : ∀ p : Fin n → Prop, ∀ [DecidablePred p],
      (Qᶜ.filter p).card = ∑ w ∈ Qᶜ, if p w then 1 else 0 := by
    intro p _
    rw [← sum_filter, sum_const, smul_eq_mul, mul_one]
  rw [hcount, ← sum_add_distrib]
  apply sum_congr rfl
  intro w _
  have hpos : 0 < (G.neighborFinset w ∩ A).card ↔ ∃ x ∈ A, G.Adj w x := by
    simp [card_pos, Finset.Nonempty, mem_neighborFinset, and_comm]
  by_cases hw : G.Adj w y
  · have he : G.neighborFinset w ∩ insert y A = insert y (G.neighborFinset w ∩ A) := by
      ext x
      simp only [mem_inter, mem_insert, mem_neighborFinset]
      grind
    rw [he, card_insert_of_notMem (by simp [hy])]
    simp only [← hpos, hw, true_and]
    split <;> omega
  · have he : G.neighborFinset w ∩ insert y A = G.neighborFinset w ∩ A := by
      ext x
      simp only [mem_inter, mem_insert, mem_neighborFinset]
      grind
    simp [he, hw]

private theorem two_slots (h : DeletionMinimal G) (hQ : G.IsClique (Q : Set (Fin n)))
    {A : Finset (Fin n)} {y : Fin n} (hy : y ∈ Q) (hout : y ∉ A) (hAQ : A ⊆ Q)
    (hsize : 3 ≤ A.card) : 2 ≤ (slots G Q A y).card := by
  let sig := fun x => (slots G Q A y).filter (fun w => G.Adj w x)
  have hs : A.card ≤ (slots G Q A y).powerset.card := by
    refine card_le_card_of_injOn sig (fun _ _ => mem_powerset.mpr (filter_subset _ _)) ?_
    intro x hx z hz he
    have hx' : x ∈ Q.erase y := mem_erase.mpr ⟨ne_of_mem_of_not_mem hx hout, hAQ hx⟩
    have hz' : z ∈ Q.erase y := mem_erase.mpr ⟨ne_of_mem_of_not_mem hz hout, hAQ hz⟩
    apply h.link_signatures_injective hQ hy hx' hz'
    ext w
    have he' := Finset.ext_iff.mp he w
    simp only [sig, mem_filter, slots, mem_compl] at he'
    change x ∈ A at hx
    change z ∈ A at hz
    simp only [Set.mem_ofPred_eq]
    constructor
    · rintro ⟨hw, hyw, hxw⟩
      exact ⟨hw, hyw, (he'.mp ⟨⟨hw, hyw.symm, x, hx, hxw.symm⟩, hxw.symm⟩).2.symm⟩
    · rintro ⟨hw, hyw, hzw⟩
      exact ⟨hw, hyw, (he'.mpr ⟨⟨hw, hyw.symm, z, hz, hzw.symm⟩, hzw.symm⟩).2.symm⟩
  rw [card_powerset] at hs
  by_contra! hsmall
  have hcases : (slots G Q A y).card = 0 ∨ (slots G Q A y).card = 1 := by omega
  rcases hcases with he | he <;> rw [he] at hs <;> omega

private theorem extend_cost (h : DeletionMinimal G) (hQ : G.IsClique (Q : Set (Fin n)))
    {A : Finset (Fin n)} (hsize : 3 ≤ A.card)
    (hbase : 2 * A.card ≤ cost G Q A + 2) (B : Finset (Fin n)) (hB : A ∪ B ⊆ Q) :
    2 * (A ∪ B).card ≤ cost G Q (A ∪ B) + 2 := by
  induction B using Finset.induction_on with
  | empty => simpa using hbase
  | @insert y B _ ih =>
    rw [union_insert] at hB ⊢
    have hs := (insert_subset_iff.mp hB)
    have hi := ih hs.2
    by_cases hy : y ∈ A ∪ B
    · rwa [insert_eq_of_mem hy]
    have ha := hsize.trans (card_le_card (subset_union_left (s₂ := B)))
    have ht := two_slots h hQ hs.1 hy hs.2 ha
    rw [cost_insert hy, card_insert_of_notMem hy]
    omega

/-- Once any triple or larger seed has the requisite cost against the fixed
exterior, injectivity gives the bound on the entire marked clique. -/
theorem DeletionMinimal.excess_of_seed (h : DeletionMinimal G)
    (hQ : G.IsClique (Q : Set (Fin n))) {A : Finset (Fin n)}
    (hA : A ⊆ Q) (hsize : 3 ≤ A.card)
    (hbase : 2 * A.card ≤ (∑ w ∈ Qᶜ, ((G.neighborFinset w ∩ A).card - 1)) + 2) :
    2 * Q.card - 2 ≤ traceExcess G Q := by
  have ht := extend_cost h hQ hsize hbase Q (union_subset hA Subset.rfl)
  rw [union_eq_right.mpr hA] at ht
  change 2 * Q.card - 2 ≤ cost G Q Q
  omega

end LowerBound

end Erdos151
