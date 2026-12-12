import problem151.Structure

/-! Induced extensions, sharp intervals and marked-clique reductions for Erdős #151. -/

namespace Erdos151

open Finset SimpleGraph

variable {m n k b q : ℕ} {G : SimpleGraph (Fin n)}

/-- A free set in an induced graph stays free in the ambient graph, with the
induced vertices labelled by an arbitrary embedding. -/
theorem IsFree.map_of_comap (f : Fin m ↪ Fin n) {S : Finset (Fin m)}
    (h : IsFree (G.comap f) S) : IsFree G (S.map f) := by
  intro C hC hsub
  let T := S.filter fun x => f x ∈ C
  have heq : T.map f = C := by
    ext y
    constructor
    · intro hy
      obtain ⟨x, hx, rfl⟩ := mem_map.mp hy
      exact (mem_filter.mp hx).2
    · intro hy
      obtain ⟨x, hx, rfl⟩ := mem_map.mp (hsub hy)
      exact mem_map.mpr ⟨x, mem_filter.mpr ⟨hx, hy⟩, rfl⟩
  apply h (C := T) _ (filter_subset _ _)
  refine ⟨⟨?_, ?_⟩, by rw [← card_map f, heq]; exact hC.2⟩
  · intro x hx y hy hxy
    exact hC.1.1 (mem_filter.mp hx).2 (mem_filter.mp hy).2 (f.injective.ne hxy)
  · intro U hU hTU
    have hcl : G.IsClique (↑(U.map f) : Set (Fin n)) := by
      intro x hx y hy hxy
      obtain ⟨a, ha, rfl⟩ := mem_map.mp hx
      obtain ⟨c, hc, rfl⟩ := mem_map.mp hy
      exact hU ha hc (fun he => hxy (congrArg f he))
    have hCU : C ⊆ U.map f := heq ▸ map_subset_map.mpr hTU
    exact map_subset_map.mp (heq.symm ▸ hC.1.le_of_ge hcl hCU : U.map f ⊆ T.map f)

/-- A threshold proved only at order m applies inside every larger vertex set. -/
theorem free_subset_of_threshold
    (h : ∀ F : SimpleGraph (Fin m), ∃ S, IsFree F S ∧ S.card = k)
    {R : Finset (Fin n)} (hR : m ≤ R.card) :
    ∃ S ⊆ R, IsFree G S ∧ S.card = k := by
  obtain ⟨T, hTR, hT⟩ := exists_subset_card_eq hR
  let f : Fin m ↪ Fin n := (equivFinOfCardEq hT).symm.toEmbedding.trans (.subtype _)
  obtain ⟨S, hS, hc⟩ := h (G.comap f)
  refine ⟨S.map f, ?_, hS.map_of_comap f, by rwa [card_map]⟩
  intro v hv
  obtain ⟨x, _, rfl⟩ := mem_map.mp hv
  exact hTR ((equivFinOfCardEq hT).symm x).property

/-- Universal free-set existence is monotone in the order. -/
theorem universal_free_mono
    (h : ∀ F : SimpleGraph (Fin m), ∃ S, IsFree F S ∧ S.card = k)
    (hmn : m ≤ n) (F : SimpleGraph (Fin n)) : ∃ S, IsFree F S ∧ S.card = k := by
  obtain ⟨S, _, hS, hc⟩ := free_subset_of_threshold (G := F) h
    (R := univ) (by simpa using hmn)
  exact ⟨S, hS, hc⟩

/-- Any free subset of the full support residual, including vertices that
also see other anchors, has size at most b − (q − 1). -/
theorem full_support_card_le {Q R : Finset (Fin n)} {i : Fin n}
    (hNo : ¬ ∃ T, IsFree G T ∧ T.card = b + 1)
    (hQ : G.IsNClique q Q) (hi : i ∈ Q) (hdis : Disjoint R Q)
    (hs : ∀ x ∈ R, G.Adj x i ∨ ∀ v ∈ Q, ¬ G.Adj x v)
    (hR : IsFree G R) : R.card + (q - 1) ≤ b := by
  classical
  by_contra! hlarge
  have hfree := free_union_erase_anchor hR hQ.1 hi hs
  have hsize : b + 1 ≤ (R ∪ Q.erase i).card := by
    rw [card_union_of_disjoint (hdis.mono_right (erase_subset _ _)), card_erase_of_mem hi, hQ.2]
    exact hlarge
  obtain ⟨T, hT, hc⟩ := exists_subset_card_eq hsize
  exact hNo ⟨T, fun _ hC hsub => hfree hC (hsub.trans hT), hc⟩

/-- Induced form of the full-support bound. The embedding can label any
subset of the zero fibre together with the exterior neighbors of i. -/
theorem full_support_induced_card_le {Q : Finset (Fin n)} {i : Fin n}
    (hNo : ¬ ∃ T, IsFree G T ∧ T.card = b + 1)
    (hQ : G.IsNClique q Q) (hi : i ∈ Q) (f : Fin m ↪ Fin n)
    (hout : ∀ x, f x ∉ Q) (hs : ∀ x, G.Adj (f x) i ∨ ∀ v ∈ Q, ¬ G.Adj (f x) v)
    {S : Finset (Fin m)} (hS : IsFree (G.comap f) S) : S.card + (q - 1) ≤ b := by
  rw [← card_map f]
  apply full_support_card_le hNo hQ hi _ _ (hS.map_of_comap f)
  · apply Finset.disjoint_left.mpr
    intro y hy
    obtain ⟨x, _, rfl⟩ := mem_map.mp hy
    exact hout x
  · intro y hy
    obtain ⟨x, _, rfl⟩ := mem_map.mp hy
    exact hs x

/-- A free set avoiding v may absorb v whenever a neighbor w of v
sees every neighbor of v in the set. Any newly forbidden clique would
lie entirely inside the open neighborhood of w. -/
theorem free_insert_of_link_covered {v w : Fin n} {S : Finset (Fin n)}
    (hS : IsFree G S) (hvw : G.Adj v w)
    (hc : ∀ x ∈ S, G.Adj v x → G.Adj w x) : IsFree G (insert v S) := by
  classical
  intro C hC hsub
  have hvC : v ∈ C := by
    by_contra hn
    apply hS hC
    intro x hx
    exact (mem_insert.mp (hsub hx)).resolve_left (ne_of_mem_of_not_mem hx hn)
  apply neighborFinset_free G w hC
  intro x hx
  apply (G.mem_neighborFinset _ _).mpr
  by_cases hxv : x = v
  · exact hxv.symm ▸ hvw.symm
  · exact hc x ((mem_insert.mp (hsub hx)).resolve_left hxv) (hC.1.1 hvC hx (Ne.symm hxv))

/-- A b-set threshold m forces a degree lower bound at either end of
an edge, with a bonus for every common neighbor. -/
theorem link_intersection_bound [DecidableRel G.Adj]
    (h : ∀ F : SimpleGraph (Fin m), ∃ S, IsFree F S ∧ S.card = b)
    (hNo : ¬ ∃ T, IsFree G T ∧ T.card = b + 1)
    {v w : Fin n} (hvw : G.Adj v w) :
    n + (G.neighborFinset v ∩ G.neighborFinset w).card ≤ m + G.degree v := by
  let R := (insert v (G.neighborFinset v \ G.neighborFinset w))ᶜ
  have hR : R.card < m := by
    by_contra! hlarge
    obtain ⟨S, hSR, hS, hcard⟩ := free_subset_of_threshold (G := G) h hlarge
    have hv : v ∉ S := fun hx => (mem_compl.mp (hSR hx)) (mem_insert_self _ _)
    apply hNo ⟨insert v S, free_insert_of_link_covered hS hvw ?_, by
      rw [card_insert_of_notMem hv, hcard]⟩
    intro x hx hvx
    by_contra hwx
    exact (mem_compl.mp (hSR hx)) (mem_insert_of_mem
      (mem_sdiff.mpr ⟨(G.mem_neighborFinset _ _).mpr hvx,
        fun hxw => hwx ((G.mem_neighborFinset _ _).mp hxw)⟩))
  have hc := card_sdiff_add_card_inter (G.neighborFinset v) (G.neighborFinset w)
  rw [card_neighborFinset_eq_degree] at hc
  have hv : v ∉ G.neighborFinset v \ G.neighborFinset w := by simp [mem_neighborFinset]
  unfold R at hR
  rw [card_compl, Fintype.card_fin, card_insert_of_notMem hv] at hR
  omega

/-- A clique of size q gives q − 2 common neighbors on each edge.
This reduction uses only the preceding free threshold. -/
theorem cliqueFree_of_link_threshold
    (h : ∀ F : SimpleGraph (Fin m), ∃ S, IsFree F S ∧ S.card = b)
    (hNo : ¬ ∃ T, IsFree G T ∧ T.card = b + 1)
    (hq : 2 ≤ q) (hsize : m + b < n + (q - 2)) : G.CliqueFree q := by
  classical
  intro Q hQ
  obtain ⟨v, w, hv, hw, hne⟩ := one_lt_card_iff.mp (by rw [hQ.2]; omega : 1 < Q.card)
  have hsub : (Q.erase v).erase w ⊆ G.neighborFinset v ∩ G.neighborFinset w := by
    intro x hx
    obtain ⟨hxw, hxv, hxQ⟩ := (show x ≠ w ∧ x ≠ v ∧ x ∈ Q from by simpa using hx)
    exact mem_inter.mpr ⟨(G.mem_neighborFinset _ _).mpr (hQ.1 hv hxQ hxv.symm),
      (G.mem_neighborFinset _ _).mpr (hQ.1 hw hxQ hxw.symm)⟩
  have ht := card_le_card hsub
  rw [card_erase_of_mem (mem_erase.mpr ⟨hne.symm, hw⟩), card_erase_of_mem hv, hQ.2] at ht
  have hlink := link_intersection_bound h hNo (hQ.1 hv hw hne)
  have hd := degree_lt_of_no_free G hNo v
  omega

/-- The K₄ case at 50 follows directly from the universal order-41 bound. -/
theorem order50_cliqueFree_four
    (h41 : ∀ F : SimpleGraph (Fin 41), ∃ S, IsFree F S ∧ S.card = 10)
    (F : SimpleGraph (Fin 50)) (hNo : ¬ ∃ T, IsFree F T ∧ T.card = 11) :
    F.CliqueFree 4 :=
  cliqueFree_of_link_threshold h41 hNo (by decide) (by decide)

/-- Delete an edge if it has a common neighbor preceding both its ends.
Every triangle loses an edge. If each edge lies in at most one triangle,
the least vertex of each nontrivial maximal clique keeps its incident
edges in that clique. -/
theorem spanning_triangleFree_of_link_bound [DecidableRel G.Adj]
    (hlink : ∀ v w, G.Adj v w →
      (G.neighborFinset v ∩ G.neighborFinset w).card ≤ 1) :
    ∃ F : SimpleGraph (Fin n), F ≤ G ∧ F.CliqueFree 3 ∧
      ∀ S : Finset (Fin n), F.IsIndepSet (S : Set (Fin n)) → IsFree G S := by
  let F : SimpleGraph (Fin n) :=
    { Adj := fun v w => G.Adj v w ∧ ∀ x, G.Adj v x → G.Adj w x → ¬ (x < v ∧ x < w)
      symm := ⟨fun v w h => ⟨h.1.symm, fun x hx hy hlt => h.2 x hy hx hlt.symm⟩⟩
      loopless := ⟨fun _ h => G.irrefl h.1⟩ }
  refine ⟨F, fun _ _ h => h.1, ?_, ?_⟩
  · intro T hT
    obtain ⟨x, y, z, hxy, hxz, hyz, _⟩ := is3Clique_iff.mp hT
    have h1 := hxy.2 z hxz.1 hyz.1
    have h2 := hxz.2 y hxy.1 hyz.1.symm
    have h3 := hyz.2 x hxy.1.symm hxz.1.symm
    have := hxy.1.ne
    have := hxz.1.ne
    have := hyz.1.ne
    omega
  · intro S hS C hC hsub
    have htwo := hC.2
    have hpos : C.Nonempty := card_pos.mp (by omega)
    let v := C.min' hpos
    have hv := C.min'_mem hpos
    obtain ⟨w, hw⟩ := card_pos.mp (show 0 < (C.erase v).card by
      rw [card_erase_of_mem hv]; omega)
    obtain ⟨hwv, hwC⟩ := mem_erase.mp hw
    have hvw := hC.1.1 hv hwC hwv.symm
    apply hS (hsub hv) (hsub hwC) hwv.symm
    refine ⟨hvw, ?_⟩
    intro x hvx hwx hlt
    have hxC : x ∈ C := by
      have hcl : G.IsClique (↑(insert x C) : Set (Fin n)) := by
        rw [coe_insert]
        apply hC.1.1.insert
        intro y hy hxy
        by_cases hyv : y = v
        · exact hyv.symm ▸ hvx.symm
        by_cases hyw : y = w
        · exact hyw.symm ▸ hwx.symm
        exfalso
        apply hxy
        apply card_le_one_iff.mp (hlink v w hvw)
        · exact mem_inter.mpr ⟨(G.mem_neighborFinset _ _).mpr hvx,
            (G.mem_neighborFinset _ _).mpr hwx⟩
        · exact mem_inter.mpr ⟨(G.mem_neighborFinset _ _).mpr (hC.1.1 hv hy (Ne.symm hyv)),
            (G.mem_neighborFinset _ _).mpr (hC.1.1 hwC hy (Ne.symm hyw))⟩
      exact hC.1.le_of_ge hcl (subset_insert _ _) (mem_insert_self _ _)
    exact (C.min'_le x hxC).not_gt hlt.1

/-- If the jump in the Ramsey threshold is at least b − 1, the
preceding universal free-set bound suffices for the next step. -/
theorem free_succ_of_link_threshold
    (h : ∀ F : SimpleGraph (Fin m), ∃ S, IsFree F S ∧ S.card = b)
    (hr : ∀ F : SimpleGraph (Fin n), F.CliqueFree 3 → ∃ S, F.IsNIndepSet (b + 1) S)
    (hgap : m + b ≤ n + 1) (F : SimpleGraph (Fin n)) :
    ∃ S, IsFree F S ∧ S.card = b + 1 := by
  classical
  by_contra hNo
  have hlink (v w : Fin n) (hvw : F.Adj v w) :
      (F.neighborFinset v ∩ F.neighborFinset w).card ≤ 1 := by
    have := link_intersection_bound h hNo hvw
    have := degree_lt_of_no_free F hNo v
    omega
  obtain ⟨L, _, hL, hlift⟩ := spanning_triangleFree_of_link_bound hlink
  obtain ⟨S, hi, hc⟩ := hr L hL
  exact hNo ⟨S, hlift S hi, hc⟩

/-- Conditional only on the order-41 free-set bound and R(3,11) ≤ 50.
No independent K₄-free theorem is needed at order 50. -/
theorem order50_from_order41
    (h41 : ∀ F : SimpleGraph (Fin 41), ∃ S, IsFree F S ∧ S.card = 10)
    (h50 : ∀ F : SimpleGraph (Fin 50), F.CliqueFree 3 → ∃ S, F.IsNIndepSet 11 S)
    (F : SimpleGraph (Fin 50)) : ∃ S, IsFree F S ∧ S.card = 11 :=
  free_succ_of_link_threshold h41 h50 (by decide) F

/-- Omitting i gives a free (q − 1)-set that can be augmented from
the common anticomplete exterior. The parameter m is a universal
threshold for the remaining k vertices. -/
theorem cliqueFree_of_exterior_threshold
    (h : ∀ F : SimpleGraph (Fin m), ∃ S, IsFree F S ∧ S.card = k)
    (hNo : ¬ ∃ T, IsFree G T ∧ T.card = b + 1)
    (hq : 0 < q) (htarget : b < k + (q - 1))
    (hsize : q + (q - 1) * (b + 1 - q) + m ≤ n) : G.CliqueFree q := by
  classical
  intro Q hQ
  obtain ⟨i, hi⟩ := card_pos.mp (show 0 < Q.card by rwa [hQ.2])
  let outside := fun v => G.neighborFinset v \ Q
  let B := (Q.erase i).biUnion outside
  have hout (v : Fin n) (hv : v ∈ Q.erase i) : (outside v).card ≤ b + 1 - q := by
    have hvQ := mem_of_mem_erase hv
    have hsub : Q.erase v ⊆ G.neighborFinset v ∩ Q := by
      intro w hw
      have hwQ := mem_of_mem_erase hw
      exact mem_inter.mpr ⟨(G.mem_neighborFinset _ _).mpr
        (hQ.1 hvQ hwQ (ne_of_mem_erase hw).symm), hwQ⟩
    have hc := card_le_card hsub
    rw [card_erase_of_mem hvQ, hQ.2] at hc
    have hd := degree_lt_of_no_free G hNo v
    have he := card_sdiff_add_card_inter (G.neighborFinset v) Q
    rw [card_neighborFinset_eq_degree] at he
    unfold outside
    omega
  have hB : B.card ≤ (q - 1) * (b + 1 - q) := by
    calc
      _ ≤ ∑ v ∈ Q.erase i, (outside v).card := card_biUnion_le
      _ ≤ ∑ _v ∈ Q.erase i, (b + 1 - q) := sum_le_sum hout
      _ = _ := by simp [card_erase_of_mem hi, hQ.2]
  have hR : m ≤ (Q ∪ B)ᶜ.card := by
    rw [card_compl, Fintype.card_fin]
    have hc := card_union_le Q B
    rw [hQ.2] at hc
    omega
  obtain ⟨S, hSR, hS, hc⟩ := free_subset_of_threshold (G := G) h hR
  have hdis : Disjoint S Q := Finset.disjoint_left.mpr
    fun _ hx hxQ => (mem_compl.mp (hSR hx)) (mem_union_left _ hxQ)
  have hs : ∀ x ∈ S, G.Adj x i ∨ ∀ v ∈ Q, ¬ G.Adj x v := by
    intro x hx
    by_cases hxi : G.Adj x i
    · exact Or.inl hxi
    right
    intro v hv hxv
    have hvi : v ≠ i := fun he => hxi (he ▸ hxv)
    have hxQ : x ∉ Q := Finset.disjoint_left.mp hdis hx
    have hxB : x ∈ B := mem_biUnion.mpr ⟨v, mem_erase.mpr ⟨hvi, hv⟩,
      mem_sdiff.mpr ⟨(G.mem_neighborFinset _ _).mpr hxv.symm, hxQ⟩⟩
    exact (mem_compl.mp (hSR hx)) (mem_union_right _ hxB)
  have hsmall := full_support_card_le hNo hQ hi hdis hs hS
  rw [hc] at hsmall
  exact htarget.not_ge hsmall

/-- The elementary threshold 19 is enough here, without a Ramsey input. -/
theorem order50_cliqueFree_six (F : SimpleGraph (Fin 50))
    (hNo : ¬ ∃ T, IsFree F T ∧ T.card = 11) : F.CliqueFree 6 := by
  refine cliqueFree_of_exterior_threshold (m := 19) (k := 6) (b := 10)
    ?_ hNo (by decide) (by decide) (by decide)
  intro L
  classical
  obtain ⟨S, _, hS, hc⟩ := free_six_of_nineteen (G := L) (T := univ) (by simp)
  exact ⟨S, hS, hc⟩

theorem order28_cliqueFree_five (F : SimpleGraph (Fin 28))
    (hNo : ¬ ∃ T, IsFree F T ∧ T.card = 8) : F.CliqueFree 5 := by
  refine cliqueFree_of_exterior_threshold (m := 9) (k := 4) (b := 7)
    ?_ hNo (by decide) (by decide) (by decide)
  intro L
  classical
  obtain ⟨S, _, hS, hc⟩ := free_four_of_nine (G := L) (T := univ) (by simp)
  exact ⟨S, hS, hc⟩

/-- In a triangle-free graph, every free set is independent, since even
one edge would already be a nontrivial maximal clique. -/
theorem IsFree.indep_of_triangleFree {S : Finset (Fin n)} (hS : IsFree G S)
    (hG : G.CliqueFree 3) : G.IsIndepSet (S : Set (Fin n)) := by
  intro x hx y hy hxy hadj
  have he : G.IsNClique 2 {x, y} := by
    refine ⟨?_, card_pair hxy⟩
    rw [coe_insert, coe_singleton, isClique_pair]
    exact fun _ => hadj
  apply hS (C := {x, y}) _ (insert_subset hx (singleton_subset_iff.mpr hy))
  refine ⟨⟨he.1, ?_⟩, he.2.ge⟩
  intro T hT hsub v hv
  by_contra hn
  exact hG _ (he.insert fun z hz => hT hv (hsub hz) (ne_of_mem_of_not_mem hz hn).symm)

/-- A universal free-set bound at the left endpoint and a triangle-free
witness at the right endpoint give exact transversal maxima throughout
the interval. The witness at n is the induced initial segment. -/
theorem sharp_transversal_interval {M : ℕ}
    (h : ∀ F : SimpleGraph (Fin m), ∃ S, IsFree F S ∧ S.card = k)
    (W : SimpleGraph (Fin M)) (hW : W.CliqueFree 3)
    (hsmall : ¬ ∃ S, W.IsNIndepSet (k + 1) S) (hlo : m ≤ n) (hhi : n ≤ M) :
    (∀ F : SimpleGraph (Fin n), F.cliqueTransversalNumber ≤ n - k) ∧
    (∃ F : SimpleGraph (Fin n), F.CliqueFree 3 ∧ F.cliqueTransversalNumber = n - k) := by
  have hk : k ≤ n := by
    obtain ⟨S, _, hc⟩ := universal_free_mono h hlo ⊥
    simpa [hc] using card_le_univ S
  have hub (F : SimpleGraph (Fin n)) : F.cliqueTransversalNumber ≤ n - k :=
    (exists_free_iff_transversal_le F hk).mp (universal_free_mono h hlo F)
  let f := Fin.castLEEmb hhi
  let F := W.comap f
  have hF : F.CliqueFree 3 := by
    intro T hT
    apply hW (T.map f)
    refine ⟨?_, by rw [card_map, hT.2]⟩
    intro x hx y hy hxy
    obtain ⟨a, ha, rfl⟩ := mem_map.mp hx
    obtain ⟨c, hc, rfl⟩ := mem_map.mp hy
    exact hT.1 ha hc (fun he => hxy (congrArg f he))
  refine ⟨hub, F, hF, le_antisymm (hub F) ?_⟩
  by_contra! hlt
  obtain ⟨S, hS, hc⟩ := (exists_free_iff_transversal_le F (k := k + 1) (by omega)).mpr
    (by omega)
  exact hsmall ⟨S.map f, (hS.map_of_comap f).indep_of_triangleFree hW, by rwa [card_map]⟩

end Erdos151
