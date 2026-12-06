import Solution

/-! This adapter is checked against SanskarX10's public Palomar project.
The classical Ramsey upper bounds are explicit hypotheses. -/

namespace Erdos151Order41Audit

open SimpleGraph

private theorem le_H_of_independence {n k : ℕ}
    (h : ∀ G : SimpleGraph (Fin n), G.CliqueFree 3 → ∃ s, G.IsNIndepSet k s) :
    k ≤ Erdos151.H n := by
  let sizes : Set ℕ :=
    {j | ∀ G : SimpleGraph (Fin n), G.CliqueFree 3 → ∃ s, G.IsNIndepSet j s}
  have hk : k ∈ sizes := h
  change k ≤ sSup sizes
  apply le_csSup _ hk
  refine ⟨n, ?_⟩
  intro j hj
  obtain ⟨s, hs⟩ := hj (⊥ : SimpleGraph (Fin n)) (cliqueFree_bot (by decide))
  simpa [hs.card_eq] using Finset.card_le_univ s

theorem H41_eq_ten
    (ramsey41 : ∀ G : SimpleGraph (Fin 41), G.CliqueFree 3 → ∃ s, G.IsNIndepSet 10 s) :
    Erdos151.H 41 = 10 := by
  have lower := le_H_of_independence ramsey41
  have upper : ¬ 11 ≤ Erdos151.H 41 := fun h => by
    have := OMA.ramseyBound46 41 h
    omega
  omega

theorem order41_cliqueFreeFour
    (ramsey28 : ∀ G : SimpleGraph (Fin 28), G.CliqueFree 3 → ∃ s, G.IsNIndepSet 8 s)
    (ramsey41 : ∀ G : SimpleGraph (Fin 41), G.CliqueFree 3 → ∃ s, G.IsNIndepSet 10 s)
    (G : SimpleGraph (Fin 41)) (hG : G.CliqueFree 4) :
    G.cliqueTransversalNumber ≤ 31 := by
  have h10 := H41_eq_ten ramsey41
  have bound := Erdos151.cliqueTransversal_partial (le_H_of_independence ramsey28)
    41 G hG (by decide) (by omega)
  simpa [h10] using bound

theorem order41_from_high_clique_exclusions
    (ramsey28 : ∀ G : SimpleGraph (Fin 28), G.CliqueFree 3 → ∃ s, G.IsNIndepSet 8 s)
    (ramsey41 : ∀ G : SimpleGraph (Fin 41), G.CliqueFree 3 → ∃ s, G.IsNIndepSet 10 s)
    (higher : ∀ G : SimpleGraph (Fin 41), ¬ G.CliqueFree 4 →
      G.cliqueTransversalNumber ≤ 31)
    (G : SimpleGraph (Fin 41)) : G.cliqueTransversalNumber ≤ 41 - Erdos151.H 41 := by
  classical
  rw [H41_eq_ten ramsey41]
  by_cases hG : G.CliqueFree 4
  · exact order41_cliqueFreeFour ramsey28 ramsey41 G hG
  · exact higher G hG

#print axioms H41_eq_ten
#print axioms order41_cliqueFreeFour
#print axioms order41_from_high_clique_exclusions

end Erdos151Order41Audit
