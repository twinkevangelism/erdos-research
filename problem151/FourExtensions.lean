import problem151.Structure

/-! A certificate for the six-support constraint on four admissible extensions. -/

namespace Erdos151

open Finset SimpleGraph

private abbrev Pair4 := {p : Fin 4 × Fin 4 // p.1 < p.2}

private def pairs : List Pair4 := [
  ⟨(0, 1), by decide⟩, ⟨(0, 2), by decide⟩, ⟨(0, 3), by decide⟩,
  ⟨(1, 2), by decide⟩, ⟨(1, 3), by decide⟩, ⟨(2, 3), by decide⟩]

private def singletonTriangle (c : Fin 4 → Fin 3) (e : Pair4 → Bool) : Bool :=
  ([0, 1, 2, 3] : List (Fin 4)).any fun i =>
    ([0, 1, 2, 3] : List (Fin 4)).any fun j =>
      ([0, 1, 2, 3] : List (Fin 4)).any fun k =>
        if hi : i < j then
          if hj : j < k then
            c i == 1 && c j == 1 && c k == 1 &&
              e ⟨(i, j), hi⟩ && e ⟨(j, k), hj⟩ && e ⟨(i, k), hi.trans hj⟩
          else false
        else false

private def endpointSupport (c : Fin 4 → Fin 3) (e : Pair4 → Bool) : Bool :=
  pairs.all fun p => !e p || (c p.1.1 != 0 && c p.1.2 != 0)

private def countEdge (e : Pair4 → Bool) : ℕ :=
  pairs.countP e

private def supportCost (c : Fin 4 → Fin 3) : ℕ :=
  (c 0).val + (c 1).val + (c 2).val + (c 3).val

set_option maxHeartbeats 0 in
set_option maxRecDepth 100000 in
private theorem finite_capacity : ∀ (c : Fin 4 → Fin 3) (e : Pair4 → Bool),
    endpointSupport c e = true → singletonTriangle c e = false →
    countEdge e ≤ supportCost c := by
  decide +kernel

private theorem pairs_complete : ∀ p : Pair4, p ∈ pairs := by decide

private theorem pairs_card : Fintype.card Pair4 = 6 := by decide

private theorem countEdge_card (e : Pair4 → Bool) :
    countEdge e = (Finset.univ.filter fun p => e p).card := by
  unfold countEdge
  have hcomplete : pairs.toFinset = Finset.univ := by
    ext p
    simp [pairs_complete]
  have hn : pairs.Nodup := by decide
  rw [← hcomplete, ← List.toFinset_filter, List.toFinset_card_of_nodup (hn.filter _)]
  exact List.countP_eq_length_filter

private theorem singletonTriangle_eq_false (c : Fin 4 → Fin 3) (e : Pair4 → Bool)
    (h : ∀ (i j k : Fin 4) (hij : i < j) (hjk : j < k), c i = 1 → c j = 1 → c k = 1 →
      e ⟨(i, j), hij⟩ = true → e ⟨(j, k), hjk⟩ = true →
      e ⟨(i, k), hij.trans hjk⟩ = true → False) :
    singletonTriangle c e = false := by
  apply Bool.eq_false_iff.mpr
  intro hn
  simp only [singletonTriangle, List.any_eq_true] at hn
  obtain ⟨i, _, j, _, k, _, hh⟩ := hn
  split at hh
  next hij =>
    split at hh
    next hjk =>
      simp only [Bool.and_eq_true, beq_iff_eq] at hh
      exact h i j k hij hjk hh.1.1.1.1.1 hh.1.1.1.1.2 hh.1.1.1.2 hh.1.1.2 hh.1.2 hh.2
    next => contradiction
  next => contradiction

section Graph

variable {n : ℕ} {G : SimpleGraph (Fin n)} {S Q : Finset (Fin n)}

private theorem common_neighbor_extends {C : Finset (Fin n)} {v : Fin n}
    (hC : G.IsBigMaximalClique C) (h : ∀ w ∈ C, G.Adj v w) : v ∈ C := by
  have hi : G.IsClique (↑(insert v C) : Set (Fin n)) := by
    rw [Finset.coe_insert]
    exact hC.1.1.insert fun w hw _ => h w hw
  exact hC.1.le_of_ge hi (Finset.subset_insert v C) (Finset.mem_insert_self v C)

private theorem four_clique_maximal (hG : G.CliqueFree 5) {C : Finset (Fin n)}
    (hC : G.IsNClique 4 C) : G.IsBigMaximalClique C := by
  refine ⟨⟨hC.1, ?_⟩, by rw [hC.2]; decide⟩
  intro T hT hs v hv
  by_contra hn
  have hh : G.IsNClique (4 + 1) (insert v C) :=
    hC.insert fun w hw => hT hv (hs hw) (ne_of_mem_of_not_mem hw hn).symm
  exact hG _ hh

private def pairTrace (Q : Finset (Fin n)) (q : Fin 4 ↪ Fin n) (p : Pair4) :
    Finset (Fin n) :=
  (Q.erase (q p.1.1)).erase (q p.1.2)

private theorem pairTrace_card (hQ : Q.card = 4) {q : Fin 4 ↪ Fin n}
    (hq : ∀ i, q i ∈ Q) (p : Pair4) : (pairTrace Q q p).card = 2 := by
  have hn : q p.1.2 ∈ Q.erase (q p.1.1) :=
    mem_erase.mpr ⟨fun h => (ne_of_lt p.2) (q.injective h).symm, hq _⟩
  rw [pairTrace, card_erase_of_mem hn, card_erase_of_mem (hq _), hQ]

private theorem pairTrace_injective {q : Fin 4 ↪ Fin n}
    (hq : ∀ i, q i ∈ Q) : Function.Injective (pairTrace Q q) := by
  intro p r h
  have hh (i : Fin 4) : (i = p.1.1 ∨ i = p.1.2) ↔ (i = r.1.1 ∨ i = r.1.2) := by
    have hm := congrArg (fun T : Finset (Fin n) => q i ∉ T) h
    have hqeq (j : Fin 4) : q i = q j ↔ i = j := ⟨fun ht => q.injective ht, congrArg q⟩
    simp only [pairTrace, mem_erase, hq, and_true, ne_eq, hqeq] at hm
    tauto
  have a := (hh p.1.1).mp (Or.inl rfl)
  have b := (hh p.1.2).mp (Or.inr rfl)
  apply Subtype.ext
  apply Prod.ext
  all_goals
    have hp := p.2
    have hr := r.2
    rcases a with a | a <;> rcases b with b | b <;> omega

private theorem erase_type_injective {q : Fin 4 ↪ Fin n} (hq : ∀ i, q i ∈ Q) :
    Function.Injective (fun i => Q.erase (q i)) := by
  intro i j he
  by_contra hne
  have hm : q i ∈ Q.erase (q j) :=
    mem_erase.mpr ⟨fun heq => hne (q.injective heq), hq _⟩
  change Q.erase (q i) = Q.erase (q j) at he
  rw [← he] at hm
  exact (notMem_erase _ _) hm

private theorem nonfree_pair_has_clique
    (hSingle : ∀ x ∈ Q, IsFree G (insert x S))
    {x y : Fin n} (hx : x ∈ Q) (hy : y ∈ Q)
    (hPair : ¬ IsFree G (insert x (insert y S))) :
    ∃ C, G.IsBigMaximalClique C ∧ C ⊆ insert x (insert y S) ∧ x ∈ C ∧ y ∈ C := by
  unfold IsFree at hPair
  push Not at hPair
  obtain ⟨C, hC, hsub⟩ := hPair
  refine ⟨C, hC, hsub, ?_, ?_⟩
  · by_contra hn
    exact hSingle y hy hC (fun v hv =>
      (mem_insert.mp (hsub hv)).resolve_left (ne_of_mem_of_not_mem hv hn))
  · by_contra hn
    apply hSingle x hx hC
    intro v hv
    rcases mem_insert.mp (hsub hv) with rfl | hv'
    · exact mem_insert_self _ _
    · exact mem_insert_of_mem ((mem_insert.mp hv').resolve_left (ne_of_mem_of_not_mem hv hn))

private theorem cover_of_pair [DecidableRel G.Adj] {q : Fin 4 ↪ Fin n}
    (hq : ∀ i, q i ∈ Q) (hQ : G.IsNClique 4 Q) (hd : Disjoint S Q)
    (hSingle : ∀ x ∈ Q, IsFree G (insert x S))
    (hPair : ∀ x ∈ Q, ∀ y ∈ Q, x ≠ y → ¬ IsFree G (insert x (insert y S)))
    (p : Pair4) :
    (∃ s ∈ S, Q.filter (G.Adj s) = pairTrace Q q p) ∨
    ∃ s ∈ S, ∃ t ∈ S, Q.filter (G.Adj s) = Q.erase (q p.1.1) ∧
      Q.filter (G.Adj t) = Q.erase (q p.1.2) ∧ G.Adj s t := by
  classical
  let P := pairTrace Q q p
  have hP : P.card = 2 := pairTrace_card hQ.2 hq p
  obtain ⟨x, y, hxy, hxyP⟩ := Finset.card_eq_two.mp hP
  have hPQ : P ⊆ Q := (erase_subset _ _).trans (erase_subset _ _)
  have hxP : x ∈ P := by rw [hxyP]; simp
  have hyP : y ∈ P := by rw [hxyP]; simp
  have hxQ := hPQ hxP
  have hyQ := hPQ hyP
  have hnotI : q p.1.1 ∉ P := fun h => (notMem_erase _ _) (mem_of_mem_erase h)
  have hnotJ : q p.1.2 ∉ P := notMem_erase _ _
  obtain ⟨C, hC, hCsub, hxC, hyC⟩ :=
    nonfree_pair_has_clique hSingle hxQ hyQ (hPair x hxQ y hyQ hxy)
  have hPC : P ⊆ C := by rw [hxyP]; exact insert_subset hxC (singleton_subset_iff.mpr hyC)
  have hnotC {i : Fin 4} (hi : q i ∉ P) : q i ∉ C := by
    intro h
    have hs := hCsub h
    simp only [mem_insert] at hs
    rcases hs with hiX | hiY | hiS
    · exact hi (hiX ▸ hxP)
    · exact hi (hiY ▸ hyP)
    · exact (Finset.disjoint_left.mp hd hiS) (hq _)
  have hex {i : Fin 4} (hi : q i ∉ P) :
      ∃ s ∈ S, s ∈ C ∧ q i ∉ Q.filter (G.Adj s) := by
    have hnot : ¬ ∀ w ∈ C, G.Adj (q i) w :=
      fun hh => hnotC hi (common_neighbor_extends hC hh)
    push Not at hnot
    obtain ⟨s, hs, hn⟩ := hnot
    have hdiff {w : Fin n} (hw : w ∈ P) : q i ≠ w :=
      fun he => hi (he ▸ hw)
    have hsS : s ∈ S := by
      have h := hCsub hs
      simp only [mem_insert] at h
      rcases h with rfl | rfl | h
      · exact (hn (hQ.1 (hq _) hxQ (hdiff hxP))).elim
      · exact (hn (hQ.1 (hq _) hyQ (hdiff hyP))).elim
      · exact h
    exact ⟨s, hsS, hs, fun h => hn (mem_filter.mp h).2.symm⟩
  by_cases hD : ∃ s ∈ S, Q.filter (G.Adj s) = P
  · exact Or.inl hD
  have htrace {s : Fin n} (hsS : s ∈ S) (hsC : s ∈ C)
      {i j : Fin 4} (hi : q i ∉ Q.filter (G.Adj s))
      (hP' : P = (Q.erase (q i)).erase (q j)) :
      Q.filter (G.Adj s) = Q.erase (q i) := by
    have hsub : P ⊆ Q.filter (G.Adj s) := by
      intro w hw
      have hwQ := hPQ hw
      have hne : s ≠ w := ne_of_mem_of_not_mem hsS (fun hwS => (Finset.disjoint_left.mp hd hwS) hwQ)
      exact mem_filter.mpr ⟨hwQ, hC.1.1 hsC (hPC hw) hne⟩
    have hj : q j ∈ Q.filter (G.Adj s) := by
      by_contra hnj
      apply hD ⟨s, hsS, subset_antisymm ?_ hsub⟩
      intro w hw
      rw [hP']
      exact mem_erase.mpr ⟨ne_of_mem_of_not_mem hw hnj,
        mem_erase.mpr ⟨ne_of_mem_of_not_mem hw hi, (mem_filter.mp hw).1⟩⟩
    ext w
    constructor
    · intro hw
      exact mem_erase.mpr ⟨ne_of_mem_of_not_mem hw hi, (mem_filter.mp hw).1⟩
    · intro hw
      by_cases hwj : w = q j
      · exact hwj ▸ hj
      · apply hsub
        rw [hP']
        exact mem_erase.mpr ⟨hwj, hw⟩
  obtain ⟨s, hsS, hsC, hs⟩ := hex hnotI
  obtain ⟨t, htS, htC, ht⟩ := hex hnotJ
  have hij : p.1.1 ≠ p.1.2 := ne_of_lt p.2
  have hsF := htrace hsS hsC hs rfl
  have htF := htrace htS htC ht (j := p.1.1) (by
    ext z
    simp only [P, pairTrace, mem_erase]
    tauto)
  have hne : s ≠ t := by
    intro he
    rw [he, htF] at hsF
    exact hij ((erase_type_injective hq hsF).symm)
  exact Or.inr ⟨s, hsS, t, htS, hsF, htF, hC.1.1 hsC htC hne⟩


private theorem other_index : ∀ i j k : Fin 4, ∃ w : Fin 4, w ≠ i ∧ w ≠ j ∧ w ≠ k := by
  decide

/-- Four pairwise blocked extensions of a free set in a K₅-free graph require six supports. -/
theorem six_supports_of_four_extensions [DecidableRel G.Adj] (hK : G.CliqueFree 5)
    (hQ : G.IsNClique 4 Q) (hDisj : Disjoint S Q)
    (hSingle : ∀ x ∈ Q, IsFree G (insert x S))
    (hPair : ∀ x ∈ Q, ∀ y ∈ Q, x ≠ y → ¬ IsFree G (insert x (insert y S))) :
    6 ≤ (S.filter fun s => 2 ≤ (Q.filter (G.Adj s)).card).card := by
  classical
  let eqv : Fin 4 ≃ ↥Q := (Fintype.equivFinOfCardEq (by simpa using hQ.2)).symm
  let q : Fin 4 ↪ Fin n := eqv.toEmbedding.trans (Function.Embedding.subtype _)
  have hq (i : Fin 4) : q i ∈ Q := (eqv i).2
  let trace := fun s => Q.filter (G.Adj s)
  let D := (univ : Finset Pair4).filter (fun p => ∃ s ∈ S, trace s = pairTrace Q q p)
  let F := fun i : Fin 4 => S.filter (fun s => trace s = Q.erase (q i))
  let E := (univ : Finset Pair4).filter
    (fun p => ∃ s ∈ F p.1.1, ∃ t ∈ F p.1.2, G.Adj s t)
  let c : Fin 4 → Fin 3 := fun i => ⟨min (F i).card 2, by omega⟩
  let e : Pair4 → Bool := fun p => decide (p ∈ E)
  have hD : D.card ≤ (S.filter fun s => (trace s).card = 2).card := by
    have hsub : D.image (pairTrace Q q) ⊆ (S.filter fun s => (trace s).card = 2).image trace := by
      intro T hT
      obtain ⟨p, hp, rfl⟩ := mem_image.mp hT
      obtain ⟨s, hs, he⟩ := (mem_filter.mp hp).2
      exact mem_image.mpr ⟨s, mem_filter.mpr ⟨hs, he.symm ▸ pairTrace_card hQ.2 hq p⟩, he⟩
    have h := card_le_card hsub
    rw [card_image_of_injective _ (pairTrace_injective hq)] at h
    exact h.trans card_image_le
  have hcover : D ∪ E = univ := by
    apply eq_univ_of_forall
    intro p
    rcases cover_of_pair hq hQ hDisj hSingle hPair p with h | ⟨s, hs, t, ht, he, he', hadj⟩
    · exact mem_union_left _ (mem_filter.mpr ⟨mem_univ _, h⟩)
    · exact mem_union_right _ (mem_filter.mpr ⟨mem_univ _,
        ⟨s, mem_filter.mpr ⟨hs, he⟩, t, mem_filter.mpr ⟨ht, he'⟩, hadj⟩⟩)
  have hEnd : endpointSupport c e = true := by
    apply List.all_eq_true.mpr
    intro p _
    by_cases hp : p ∈ E
    · obtain ⟨s, hs, t, ht, _⟩ := (mem_filter.mp hp).2
      have hs' := card_pos.mpr ⟨s, hs⟩
      have ht' := card_pos.mpr ⟨t, ht⟩
      have hcs : c p.1.1 ≠ 0 := by intro he; have := congrArg Fin.val he; dsimp [c] at this; omega
      have hct : c p.1.2 ≠ 0 := by intro he; have := congrArg Fin.val he; dsimp [c] at this; omega
      simp [e, hp, hcs, hct]
    · simp [e, hp]
  have hST : singletonTriangle c e = false := by
    apply singletonTriangle_eq_false
    intro i j k hij hjk hi hj hk heij hejk heik
    have single (i : Fin 4) (hi : c i = 1) : ∃ s, F i = {s} := by
      apply card_eq_one.mp
      have h := congrArg Fin.val hi
      dsimp [c] at h
      omega
    obtain ⟨a, ha⟩ := single i hi
    obtain ⟨b, hb⟩ := single j hj
    obtain ⟨d, hc⟩ := single k hk
    have fibres {i j : Fin 4} (hij : i < j) {a b : Fin n}
        (ha : F i = {a}) (hb : F j = {b}) (he : e ⟨(i, j), hij⟩ = true) : G.Adj a b := by
      have hm : (⟨(i, j), hij⟩ : Pair4) ∈ E := of_decide_eq_true he
      obtain ⟨s, hs, t, ht, hadj⟩ := (mem_filter.mp hm).2
      rw [ha, mem_singleton] at hs
      rw [hb, mem_singleton] at ht
      simpa [hs, ht] using hadj
    have hab := fibres hij ha hb heij
    have hbd := fibres hjk hb hc hejk
    have had := fibres (hij.trans hjk) ha hc heik
    obtain ⟨w, hwi, hwj, hwk⟩ := other_index i j k
    have hFmem {i : Fin 4} {a : Fin n} (ha : F i = {a}) : a ∈ F i := by simp [ha]
    have haS := (mem_filter.mp (hFmem ha)).1
    have hbS := (mem_filter.mp (hFmem hb)).1
    have hdS := (mem_filter.mp (hFmem hc)).1
    have hAdj {i : Fin 4} {a : Fin n} (ha : F i = {a}) (hne : w ≠ i) : G.Adj (q w) a := by
      have he := (mem_filter.mp (hFmem ha)).2
      have hm : q w ∈ Q.erase (q i) :=
        mem_erase.mpr ⟨fun ht => hne (q.injective ht), hq _⟩
      exact ((mem_filter.mp (he.symm ▸ hm)).2).symm
    have h2 : G.IsNClique 2 ({a, b} : Finset (Fin n)) := by
      refine ⟨?_, card_pair hab.ne⟩
      rw [coe_insert, coe_singleton, isClique_pair]
      exact fun _ => hab
    have h3 : G.IsNClique 3 (insert d {a, b}) := by
      apply h2.insert
      intro x hx
      simp only [mem_insert, mem_singleton] at hx
      rcases hx with rfl | rfl
      · exact had.symm
      · exact hbd.symm
    have h4 : G.IsNClique 4 (insert (q w) (insert d {a, b})) := by
      apply h3.insert
      intro x hx
      simp only [mem_insert, mem_singleton] at hx
      rcases hx with rfl | rfl | rfl
      · exact hAdj hc hwk
      · exact hAdj ha hwi
      · exact hAdj hb hwj
    apply hSingle (q w) (hq w) (four_clique_maximal hK h4)
    exact insert_subset (mem_insert_self _ _)
      (fun v hv => mem_insert_of_mem (by
        simp only [mem_insert, mem_singleton] at hv
        rcases hv with rfl | rfl | rfl
        · exact hdS
        · exact haS
        · exact hbS))
  have hE : E.card ≤ ∑ i, (F i).card := by
    have h := finite_capacity c e hEnd hST
    have hfil : (univ.filter fun p => e p) = E := by ext p; simp [e]
    rw [countEdge_card, hfil] at h
    exact h.trans (by
      have hu : (univ : Finset (Fin 4)) = {0, 1, 2, 3} := by decide
      rw [hu]
      simp [supportCost, c, Finset.sum_insert]
      omega)
  have hT : (∑ i, (F i).card) ≤ (S.filter fun s => (trace s).card = 3).card := by
    have hdis : ((univ : Finset (Fin 4)) : Set (Fin 4)).PairwiseDisjoint F := by
      intro i _ j _ hn
      apply Finset.disjoint_left.mpr
      intro s hi hj
      have heq := (mem_filter.mp hi).2.symm.trans (mem_filter.mp hj).2
      exact hn (erase_type_injective hq heq)
    rw [← card_biUnion hdis]
    apply card_le_card
    intro s hs
    obtain ⟨i, _, hs⟩ := mem_biUnion.mp hs
    obtain ⟨hS, htr⟩ := mem_filter.mp hs
    exact mem_filter.mpr ⟨hS, by rw [htr, card_erase_of_mem (hq i), hQ.2]⟩
  have hA : Disjoint (S.filter fun s => (trace s).card = 2)
      (S.filter fun s => (trace s).card = 3) := by
    apply Finset.disjoint_left.mpr
    intro s h2 h3
    have hh2 := (mem_filter.mp h2).2
    have hh3 := (mem_filter.mp h3).2
    omega
  have hcount := card_union_le D E
  rw [hcover, card_univ, pairs_card] at hcount
  have hSub : ((S.filter fun s => (trace s).card = 2) ∪
      (S.filter fun s => (trace s).card = 3)) ⊆ (S.filter fun s => 2 ≤ (trace s).card) := by
    intro s hs
    rcases mem_union.mp hs with h2 | h3
    · exact mem_filter.mpr ⟨(mem_filter.mp h2).1, (mem_filter.mp h2).2.ge⟩
    · exact mem_filter.mpr ⟨(mem_filter.mp h3).1, by rw [(mem_filter.mp h3).2]; decide⟩
  have hh := card_le_card hSub
  rw [card_union_of_disjoint hA] at hh
  exact (hcount.trans (Nat.add_le_add hD (hE.trans hT))).trans hh

/-- The graph condition behind the guarded SAT cut for four admissible extensions. -/
theorem six_supporting_neighbors [DecidableRel G.Adj]
    (hK : G.CliqueFree 5) (hNoTen : ¬ ∃ T, IsFree G T ∧ T.card = 10)
    (hS : IsFree G S) (hS8 : S.card = 8) (hQ4 : Q.card = 4)
    (hDisj : Disjoint S Q) (hSingle : ∀ x ∈ Q, IsFree G (insert x S)) :
    6 ≤ (S.filter fun s => 2 ≤ (Q.filter (G.Adj s)).card).card := by
  have hOut {x : Fin n} (hx : x ∈ Q) : x ∉ S := fun hs => (Finset.disjoint_left.mp hDisj hs) hx
  have hClique : G.IsNClique 4 Q :=
    ⟨fun x hx y hy hne => adj_of_no_free_ten_of_two_insertions hNoTen hS hS8
      (hOut hx) (hOut hy) hne (hSingle x hx) (hSingle y hy), hQ4⟩
  apply six_supports_of_four_extensions hK hClique hDisj hSingle
  intro x hx y hy hxy hF
  apply hNoTen ⟨_, hF, ?_⟩
  rw [card_insert_of_notMem (by simp [hxy, hOut hx]), card_insert_of_notMem (hOut hy), hS8]


/-- A direct specialization to the degree-eight guard in the order-41 search. -/
theorem order41_degree_eight_six_supports
    (G : SimpleGraph (Fin 41)) [DecidableRel G.Adj] {Q : Finset (Fin 41)} {v : Fin 41}
    (hK : G.CliqueFree 5) (hNoTen : ¬ ∃ T, IsFree G T ∧ T.card = 10)
    (hv : G.degree v = 8) (hQ4 : Q.card = 4) (hDisj : Disjoint (G.neighborFinset v) Q)
    (hSingle : ∀ x ∈ Q, IsFree G (insert x (G.neighborFinset v))) :
    6 ≤ ((G.neighborFinset v).filter fun s => 2 ≤ (Q.filter (G.Adj s)).card).card :=
  six_supporting_neighbors hK hNoTen (neighborFinset_free G v)
    ((G.card_neighborFinset_eq_degree v).trans hv) hQ4 hDisj hSingle

end Graph

end Erdos151
