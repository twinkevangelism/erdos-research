import Solution

/-! Uses the definitions in the pinned external project, including its own H. -/
namespace Order50Adapter
open SimpleGraph

theorem le_H_of_ramsey {n k : ℕ}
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

theorem H50_eq_eleven
    (ramsey50 : ∀ G : SimpleGraph (Fin 50), G.CliqueFree 3 → ∃ s, G.IsNIndepSet 11 s) :
    Erdos151.H 50 = 11 := by
  have lower := le_H_of_ramsey ramsey50
  have upper := OMA.ramseyBound52 50
  omega

theorem through52_cliqueFreeFour
    (ramsey28 : ∀ G : SimpleGraph (Fin 28), G.CliqueFree 3 → ∃ s, G.IsNIndepSet 8 s)
    (n : ℕ) (hn : n ≤ 52) (G : SimpleGraph (Fin n)) (hG : G.CliqueFree 4) :
    G.cliqueTransversalNumber ≤ n - Erdos151.H n := by
  have upper := OMA.ramseyBound52 n
  exact Erdos151.cliqueTransversal_partial (le_H_of_ramsey ramsey28)
    n G hG (by omega) (by omega)

theorem order50_cliqueFreeFour
    (ramsey28 : ∀ G : SimpleGraph (Fin 28), G.CliqueFree 3 → ∃ s, G.IsNIndepSet 8 s)
    (ramsey50 : ∀ G : SimpleGraph (Fin 50), G.CliqueFree 3 → ∃ s, G.IsNIndepSet 11 s)
    (G : SimpleGraph (Fin 50)) (hG : G.CliqueFree 4) :
    G.cliqueTransversalNumber ≤ 39 := by
  simpa [H50_eq_eleven ramsey50] using through52_cliqueFreeFour ramsey28 50 (by decide) G hG

end Order50Adapter
