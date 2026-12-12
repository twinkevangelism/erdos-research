import problem151.AnalyticInputs

/-! The best extension retaining the entire exterior neighborhood of a vertex. -/
namespace Erdos151
open Finset SimpleGraph
open scoped Classical
noncomputable section
variable {n : ℕ} {G : SimpleGraph (Fin n)} {J : Finset (Fin n)}

def outsideNeighbors (G : SimpleGraph (Fin n)) (J : Finset (Fin n)) (v : Fin n) :=
  Jᶜ.filter (G.Adj v)

def coreGain (G : SimpleGraph (Fin n)) (J : Finset (Fin n)) (v : Fin n) : ℕ :=
  subsetMax J (fun S => FreeIn G J S ∧ outsideNeighbors G J v ⊆ available G J S) card

theorem CoversTriangles.neighborhood_gain (h : CoversTriangles G J) (v : Fin n) :
    (outsideNeighbors G J v).card + coreGain G J v ≤ beta G := by
  have base := h.alpha_le_beta
  have hh : (outsideNeighbors G J v).card ≤ alphaOn G Jᶜ := by
    apply le_subsetMax card (filter_subset _ _)
    simpa only [outsideNeighbors, coe_filter, mem_compl] using h.attachment_independent v
  have gain : coreGain G J v ≤ beta G - (outsideNeighbors G J v).card := by
    apply subsetMax_le
    rintro S hj ⟨hf,ha⟩
    have lower : (outsideNeighbors G J v).card ≤ alphaOn G (available G J S) := by
      apply le_subsetMax card ha
      simpa only [outsideNeighbors, coe_filter, mem_compl] using h.attachment_independent v
    have upper := h.score_le hj hf
    omega
  omega

theorem CoversTriangles.high_degree_gain (h : CoversTriangles G J) (hne : (Jᶜ).Nonempty) :
    ∃ v ∈ Jᶜ, meanDegreeOn G Jᶜ ≤ ((outsideNeighbors G J v).card : ℝ) ∧
      (outsideNeighbors G J v).card + coreGain G J v ≤ beta G := by
  obtain ⟨v,hv,hm⟩ := exists_max_image Jᶜ (fun x => (outsideNeighbors G J x).card) hne
  refine ⟨v,hv,?_,h.neighborhood_gain v⟩
  unfold meanDegreeOn
  apply (div_le_iff₀ (by exact_mod_cast card_pos.mpr hne : (0 : ℝ) < (Jᶜ).card)).mpr
  rw [mul_comm, ← nsmul_eq_mul]
  apply sum_le_card_nsmul
  intro x hx
  exact_mod_cast hm x hx

theorem CoversTriangles.neighborhood_exclusion (h : CoversTriangles G J)
    (v : Fin n) {b : ℕ} (hg : b < (outsideNeighbors G J v).card + coreGain G J v) :
    b < beta G := lt_of_lt_of_le hg (h.neighborhood_gain v)

end
end Erdos151
