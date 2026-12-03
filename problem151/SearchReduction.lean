import FormalConjecturesForMathlib.Combinatorics.SimpleGraph.Clique

/-! Fixed-graph reductions for the search for a counterexample to Erdős #151. -/

namespace Erdos151

open SimpleGraph

variable {n : ℕ}

/-- A set contains no whole ambient maximal clique of size at least two. -/
def IsFree (G : SimpleGraph (Fin n)) (S : Finset (Fin n)) : Prop :=
  ∀ ⦃C⦄, G.IsBigMaximalClique C → ¬ C ⊆ S

theorem transversal_compl_iff_free (G : SimpleGraph (Fin n)) (S : Finset (Fin n)) :
    G.IsCliqueTransversal Sᶜ ↔ IsFree G S := by
  classical
  constructor
  · intro h C hC hsub
    obtain ⟨v, hvC, hv⟩ := h C hC
    exact Finset.mem_compl.mp hv (hsub hvC)
  · intro h C hC
    by_contra! hn
    apply h hC
    intro v hv
    simpa using hn v hv

theorem exists_free_iff_transversal_le (G : SimpleGraph (Fin n)) {k : ℕ} (hk : k ≤ n) :
    (∃ S, IsFree G S ∧ S.card = k) ↔ G.cliqueTransversalNumber ≤ n - k := by
  classical
  constructor
  · rintro ⟨S, hS, rfl⟩
    have h := Nat.sInf_le (s := {j | ∃ T, G.IsCliqueTransversal T ∧ T.card = j})
      (Set.mem_ofPred_eq.mpr ⟨Sᶜ, (transversal_compl_iff_free G S).mpr hS, rfl⟩)
    simpa [cliqueTransversalNumber, Finset.card_compl] using h
  · intro h
    have hT : ∃ T : Finset (Fin n), G.IsCliqueTransversal T ∧
        T.card = G.cliqueTransversalNumber := by
      have huniv : G.IsCliqueTransversal Finset.univ := by
        intro C hC
        have hpos : 0 < C.card := by
          have htwo := hC.2
          omega
        obtain ⟨v, hv⟩ := Finset.card_pos.mp hpos
        exact ⟨v, hv, Finset.mem_univ v⟩
      exact Nat.sInf_mem
        (s := {j | ∃ T, G.IsCliqueTransversal T ∧ T.card = j})
        ⟨n, Finset.univ, huniv, by simp⟩
    obtain ⟨T, hT, hcard⟩ := hT
    have hsize : k ≤ Tᶜ.card := by
      rw [Finset.card_compl, Fintype.card_fin, hcard]
      omega
    have hfree : IsFree G Tᶜ :=
      (transversal_compl_iff_free G Tᶜ).mp (by simpa using hT)
    obtain ⟨S, hsub, hS⟩ := Finset.exists_subset_card_eq hsize
    exact ⟨S, fun _ hC hsubset => hfree hC (hsubset.trans hsub), hS⟩

theorem neighborFinset_free (G : SimpleGraph (Fin n)) [DecidableRel G.Adj] (v : Fin n) :
    IsFree G (G.neighborFinset v) := by
  classical
  intro C hC hsub
  have hinsert : G.IsClique (↑(insert v C) : Set (Fin n)) := by
    rw [Finset.coe_insert]
    exact hC.1.1.insert fun w hw _ => (G.mem_neighborFinset v w).mp (hsub hw)
  have hv : v ∈ C :=
    hC.1.le_of_ge hinsert (Finset.subset_insert v C) (Finset.mem_insert_self v C)
  exact G.irrefl ((G.mem_neighborFinset v v).mp (hsub hv))

theorem degree_lt_of_no_free (G : SimpleGraph (Fin n)) [DecidableRel G.Adj] {k : ℕ}
    (h : ¬ ∃ S, IsFree G S ∧ S.card = k) (v : Fin n) : G.degree v < k := by
  by_contra! hdegree
  rw [← G.card_neighborFinset_eq_degree] at hdegree
  obtain ⟨S, hsub, hcard⟩ := Finset.exists_subset_card_eq hdegree
  exact h ⟨S, fun _ hC hsubset => neighborFinset_free G v hC (hsubset.trans hsub), hcard⟩

/-- The finite graph condition used by the order-41 counterexample search. -/
theorem order41_witness_of_no_free_ten (G : SimpleGraph (Fin 41)) {h : ℕ} (hH : 10 ≤ h)
    (hfree : ¬ ∃ S, IsFree G S ∧ S.card = 10) :
    41 - h < G.cliqueTransversalNumber := by
  have h31 : 31 < G.cliqueTransversalNumber :=
    Nat.lt_of_not_ge (mt (exists_free_iff_transversal_le G (k := 10) (by decide)).mpr hfree)
  omega

end Erdos151
