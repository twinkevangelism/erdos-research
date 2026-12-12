import problem151.SearchReduction

/-! Exact common hitting costs for a partition into two anticomplete sides and a boundary. -/
namespace Erdos151
open Finset SimpleGraph
open scoped Classical
noncomputable section
variable {n : ℕ} {G : SimpleGraph (Fin n)} {D W Q Z F : Finset (Fin n)}

/-- Maximum over subsets satisfying a predicate, with zero as the empty supremum. -/
def subsetMax (D : Finset (Fin n)) (P : Finset (Fin n) → Prop)
    (f : Finset (Fin n) → ℕ) : ℕ := (D.powerset.filter P).sup f

theorem subsetMax_le {P : Finset (Fin n) → Prop} {f : Finset (Fin n) → ℕ} {k : ℕ}
    (h : ∀ s ⊆ D, P s → f s ≤ k) : subsetMax D P f ≤ k := by
  apply Finset.sup_le
  intro s hs
  exact h s (mem_powerset.mp (mem_filter.mp hs).1) (mem_filter.mp hs).2

theorem le_subsetMax {P : Finset (Fin n) → Prop} {s : Finset (Fin n)}
    (f : Finset (Fin n) → ℕ) (hs : s ⊆ D) (hp : P s) : f s ≤ subsetMax D P f :=
  Finset.le_sup (mem_filter.mpr ⟨mem_powerset.mpr hs, hp⟩)

def beta (G : SimpleGraph (Fin n)) : ℕ := subsetMax univ (IsFree G) card

theorem IsFree.card_le_beta (h : IsFree G W) : W.card ≤ beta G :=
  le_subsetMax card (subset_univ _) h

/-- Bridge to the pinned clique-transversal objective. -/
theorem beta_eq_compl_transversal (G : SimpleGraph (Fin n)) :
    beta G = n - G.cliqueTransversalNumber := by
  apply le_antisymm
  · apply subsetMax_le
    intro S _ hs
    have bound : S.card ≤ n := by simpa using card_le_univ S
    have := (exists_free_iff_transversal_le G bound).mp ⟨S,hs,rfl⟩
    omega
  · by_cases ht : G.cliqueTransversalNumber ≤ n
    · obtain ⟨S,hs,eq⟩ := (exists_free_iff_transversal_le G
        (Nat.sub_le n G.cliqueTransversalNumber)).mpr (by omega)
      exact eq ▸ hs.card_le_beta
    · omega

/-- Each row is the nonempty trace on D of a forbidden clique inside D ∪ W. -/
def Hits (G : SimpleGraph (Fin n)) (D W K : Finset (Fin n)) : Prop :=
  K ⊆ D ∧ ∀ C, G.IsBigMaximalClique C → C ⊆ D ∪ W →
    (C ∩ D).Nonempty → (C ∩ K).Nonempty

def hitCost (G : SimpleGraph (Fin n)) (D W : Finset (Fin n)) : ℕ :=
  sInf {k | ∃ K, Hits G D W K ∧ K.card = k}

theorem hitCost_attained (G : SimpleGraph (Fin n)) (D W : Finset (Fin n)) :
    ∃ K, Hits G D W K ∧ K.card = hitCost G D W := by
  apply Nat.sInf_mem (s := {k | ∃ K, Hits G D W K ∧ K.card = k})
  exact ⟨D.card, D, ⟨Subset.rfl, fun _ _ _ h => h⟩, rfl⟩

theorem Hits.free_remainder {K : Finset (Fin n)} (h : Hits G D W K)
    (hw : IsFree G W) (hd : Disjoint D W) : IsFree G ((D \ K) ∪ W) := by
  intro C hc hs
  by_cases ht : (C ∩ D).Nonempty
  · obtain ⟨v,hv⟩ := h.2 C hc (hs.trans (union_subset_union (sdiff_subset) Subset.rfl)) ht
    obtain ⟨hvc,hvk⟩ := mem_inter.mp hv
    rcases mem_union.mp (hs hvc) with h1 | h2
    · exact (mem_sdiff.mp h1).2 hvk
    · exact disjoint_left.mp hd (h.1 hvk) h2
  · apply hw hc
    intro v hv
    exact (mem_union.mp (hs hv)).resolve_left fun hd' =>
      ht ⟨v,mem_inter.mpr ⟨hv,(mem_sdiff.mp hd').1⟩⟩

theorem free_combination (hsep : ∀ x ∈ Q, ∀ y ∈ Z, ¬ G.Adj x y)
    (hdis : Disjoint Q Z) (hf : F ⊆ Z)
    (hQ : IsFree G (Q ∪ W)) (hF : IsFree G (F ∪ W)) : IsFree G ((Q ∪ F) ∪ W) := by
  intro C hc hs
  by_cases hn : (C ∩ Q).Nonempty
  · obtain ⟨x,hx⟩ := hn
    obtain ⟨hxC,hxQ⟩ := mem_inter.mp hx
    apply hQ hc
    intro y hy
    rcases mem_union.mp (hs hy) with hy' | hw
    · rcases mem_union.mp hy' with h | h
      · exact mem_union_left _ h
      have hne : x ≠ y := fun he => disjoint_left.mp hdis hxQ (he.symm ▸ hf h)
      exact (hsep x hxQ y (hf h) (hc.1.1 hxC hy hne)).elim
    · exact mem_union_right _ hw
  · apply hF hc
    intro y hy
    rcases mem_union.mp (hs hy) with h | h
    · exact mem_union_left _ ((mem_union.mp h).resolve_left fun hq =>
        hn ⟨y,mem_inter.mpr ⟨hy,hq⟩⟩)
    · exact mem_union_right _ h

def coupledScore (G : SimpleGraph (Fin n)) (Q W F : Finset (Fin n)) : ℕ :=
  F.card + W.card + Q.card - hitCost G Q W - hitCost G F W

theorem coupledScore_le (hsep : ∀ x ∈ Q, ∀ y ∈ Z, ¬ G.Adj x y)
    (hd : Disjoint Q Z) (hw : W ⊆ (Q ∪ Z)ᶜ) (hf : F ⊆ Z)
    (hfree : IsFree G W) : coupledScore G Q W F ≤ beta G := by
  obtain ⟨A,ha,ca⟩ := hitCost_attained G Q W
  obtain ⟨B,hb,cb⟩ := hitCost_attained G F W
  have hqw : Disjoint Q W := disjoint_left.mpr fun _ hx hy =>
    mem_compl.mp (hw hy) (mem_union_left _ hx)
  have hfw : Disjoint F W := disjoint_left.mpr fun _ hx hy =>
    mem_compl.mp (hw hy) (mem_union_right _ (hf hx))
  have h := (free_combination (Q := Q \ A) (Z := Z)
    (fun x hx => hsep x (mem_sdiff.mp hx).1) (hd.mono_left sdiff_subset)
    (sdiff_subset.trans hf) (ha.free_remainder hfree hqw) (hb.free_remainder hfree hfw)).card_le_beta
  have d1 : Disjoint (Q \ A) (F \ B) :=
    hd.mono sdiff_subset (sdiff_subset.trans hf)
  have d2 : Disjoint ((Q \ A) ∪ (F \ B)) W :=
    disjoint_union_left.mpr ⟨hqw.mono_left sdiff_subset,hfw.mono_left sdiff_subset⟩
  rw [card_union_of_disjoint d2, card_union_of_disjoint d1,
    card_sdiff_of_subset ha.1, card_sdiff_of_subset hb.1] at h
  unfold coupledScore
  omega

/-- Q may in particular be any marked maximal clique, Z its zero fibre. -/
theorem global_coupling (hsep : ∀ x ∈ Q, ∀ y ∈ Z, ¬ G.Adj x y) (hd : Disjoint Q Z) :
    beta G = subsetMax (Q ∪ Z)ᶜ (IsFree G) (fun W =>
      subsetMax Z (IsFree G) (coupledScore G Q W)) := by
  apply le_antisymm
  · apply subsetMax_le
    intro S _ hs
    let W := S \ (Q ∪ Z)
    let F := S ∩ Z
    have hw : W ⊆ (Q ∪ Z)ᶜ := fun _ h => mem_compl.mpr (mem_sdiff.mp h).2
    have fw : IsFree G W := fun _ hc h => hs hc (h.trans sdiff_subset)
    have ff : IsFree G F := fun _ hc h => hs hc (h.trans inter_subset_left)
    apply le_trans _ (le_subsetMax _ hw fw)
    apply le_trans _ (le_subsetMax _ (show F ⊆ Z from inter_subset_right) ff)
    have hA : Hits G Q W (Q \ S) := by
      refine ⟨sdiff_subset, ?_⟩
      intro C hc h _
      by_contra hn
      apply hs hc
      intro x hx
      rcases mem_union.mp (h hx) with hq | hw'
      · exact by_contra fun hx' => hn ⟨x,mem_inter.mpr ⟨hx,mem_sdiff.mpr ⟨hq,hx'⟩⟩⟩
      · exact (mem_sdiff.mp hw').1
    have hB : Hits G F W ∅ := by
      refine ⟨empty_subset _, ?_⟩
      intro C hc h _
      exact (hs hc (h.trans (union_subset inter_subset_left sdiff_subset))).elim
    have ta : hitCost G Q W ≤ (Q \ S).card :=
      Nat.sInf_le (s := {k | ∃ K, Hits G Q W K ∧ K.card = k}) ⟨_,hA,rfl⟩
    have tb : hitCost G F W ≤ (∅ : Finset (Fin n)).card :=
      Nat.sInf_le (s := {k | ∃ K, Hits G F W K ∧ K.card = k}) ⟨_,hB,rfl⟩
    have eq : (S ∩ Q) ∪ F ∪ W = S := by
      ext x
      simp only [F,W,mem_union,mem_inter,mem_sdiff]
      tauto
    have eq' := congrArg Finset.card eq
    rw [card_union_of_disjoint (show Disjoint ((S ∩ Q) ∪ F) W from
      disjoint_left.mpr fun _ h hx => mem_compl.mp (hw hx)
        ((union_subset_union inter_subset_right inter_subset_right) h)),
      card_union_of_disjoint (hd.mono inter_subset_right inter_subset_right)] at eq'
    have ca := card_sdiff_add_card_inter Q S
    rw [inter_comm Q S] at ca
    unfold coupledScore
    simp only [card_empty] at tb
    unfold F at *
    change S.card ≤ (S ∩ Z).card + W.card + Q.card - hitCost G Q W - hitCost G (S ∩ Z) W
    rw [Nat.eq_zero_of_le_zero tb, Nat.sub_zero]
    omega
  · exact subsetMax_le fun _ hw h => subsetMax_le fun _ hf _ =>
      coupledScore_le hsep hd hw hf h

def zeroFibre (G : SimpleGraph (Fin n)) (Q : Finset (Fin n)) : Finset (Fin n) :=
  Qᶜ.filter fun y => ∀ x ∈ Q, ¬ G.Adj x y

theorem zeroFibre_coupling (G : SimpleGraph (Fin n)) (Q : Finset (Fin n)) :
    beta G = subsetMax (Q ∪ zeroFibre G Q)ᶜ (IsFree G) (fun W =>
      subsetMax (zeroFibre G Q) (IsFree G) (coupledScore G Q W)) :=
  global_coupling (fun x hx _ hy => (mem_filter.mp hy).2 x hx)
    (disjoint_left.mpr fun _ hx hy => mem_compl.mp (mem_filter.mp hy).1 hx)

end
end Erdos151
