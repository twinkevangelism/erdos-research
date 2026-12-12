import problem151.Exterior
import Mathlib.Analysis.SpecialFunctions.BinaryEntropy
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-! Conditional interfaces. No entropy, calculus or independence estimates are postulated. -/
namespace Erdos151
open Finset SimpleGraph
open scoped Classical
noncomputable section

def logTwo (x : ℝ) : ℝ := Real.log x / Real.log 2
def entropyRatio (u : ℝ) : ℝ :=
  Real.binEntropy u / Real.log 2 / Real.sqrt u

/-- Analytic characterization required to identify the numerical constant. -/
def EntropyOptimizer (u : ℝ) : Prop :=
  0 < u ∧ u < 1 ∧ (1+u) * Real.log (1-u) = u * Real.log u ∧
  ∀ v : ℝ, 0 < v → v ≤ 1 → entropyRatio v ≤ entropyRatio u

def traceBits (q t : ℕ) : ℝ :=
  Real.binEntropy ((t : ℝ) * (t-1 : ℝ) / ((q : ℝ) * (q-1 : ℝ))) / Real.log 2

/-- The threshold is independent of the host order and the list of traces. -/
def UniformPrice (A : ℝ) : Prop :=
  ∀ δ : ℝ, 0 < δ → ∃ N : ℕ, ∀ q ≥ N, ∀ t : ℕ, 2 ≤ t → t ≤ q →
    (q : ℝ) * traceBits q t ≤ (A+δ) * ((t-1 : ℕ) : ℝ)

def PairGrowth : Prop :=
  ∀ δ : ℝ, 0 < δ → ∃ N : ℕ, ∀ q ≥ N,
    (2-δ) * logTwo q ≤ logTwo (Nat.choose q 2)

/-- Finite aggregation, conditional on the entropy inequality for separated pairs. -/
theorem aggregate_trace_bits {m q : ℕ} (t : Fin m → ℕ) {A : ℝ}
    (hbits : logTwo (Nat.choose q 2) ≤ ∑ i, traceBits q (t i))
    (hp : ∀ i, (q : ℝ) * traceBits q (t i) ≤ A * ((t i - 1 : ℕ) : ℝ)) :
    (q : ℝ) * logTwo (Nat.choose q 2) ≤ A * ((∑ i, (t i - 1) : ℕ) : ℝ) := by
  have h := mul_le_mul_of_nonneg_left hbits (Nat.cast_nonneg (α := ℝ) q)
  rw [mul_sum] at h
  rw [Nat.cast_sum, mul_sum]
  exact h.trans (sum_le_sum fun i _ => hp i)

/-- For every strictly smaller positive coefficient, a common q threshold.
The entropy subadditivity estimate is an explicit input for each trace list. -/
theorem entropy_threshold {A c : ℝ} (ha : 0 < A) (hc : 0 < c) (hlt : c < 2/A)
    (hp : UniformPrice A) (hg : PairGrowth) :
    ∃ N : ℕ, ∀ q ≥ N, ∀ m : ℕ, ∀ t : Fin m → ℕ,
      (∀ i, 2 ≤ t i ∧ t i ≤ q) →
      logTwo (Nat.choose q 2) ≤ ∑ i, traceBits q (t i) →
      c * (q : ℝ) * logTwo q ≤ ((∑ i, (t i - 1) : ℕ) : ℝ) := by
  let δ := (2-c*A)/(1+c)
  have hd : 0 < δ := div_pos (sub_pos.mpr ((lt_div_iff₀ ha).mp hlt)) (by linarith)
  have heq : (A+δ)*c = 2-δ := by
    have he : δ * (1+c) = 2-c*A := div_mul_cancel₀ _ (by linarith)
    linarith
  obtain ⟨N,hN⟩ := hp δ hd
  obtain ⟨M,hM⟩ := hg δ hd
  refine ⟨max N M, ?_⟩
  intro q hq m t ht hb
  have hu := aggregate_trace_bits t hb (fun i =>
    hN q (le_trans (le_max_left _ _) hq) _ (ht i).1 (ht i).2)
  have hl := mul_le_mul_of_nonneg_left (hM q (le_trans (le_max_right _ _) hq))
    (Nat.cast_nonneg (α := ℝ) q)
  apply le_of_mul_le_mul_left _ (show 0 < A+δ by linarith)
  calc
    _ = (q : ℝ) * ((A+δ)*c * logTwo q) := by ring
    _ ≤ _ := by rw [heq]; exact hl.trans hu

variable {n : ℕ} {G : SimpleGraph (Fin n)} {J S : Finset (Fin n)}

def meanDegreeOn (G : SimpleGraph (Fin n)) (A : Finset (Fin n)) : ℝ :=
  (∑ x ∈ A, ((A.filter (G.Adj x)).card : ℝ)) / A.card

def shearerFactor (d : ℝ) : ℝ :=
  if d = 1 then 1/2 else (d * Real.log d - d + 1)/(d-1)^2

/-- Shearer's external theorem is needed only on this specific residual. -/
theorem beta_of_shearer (h : CoversTriangles G J) (hs : S ⊆ J) (hf : FreeIn G J S)
    (he : let R := available G J S
          (R.card : ℝ) * shearerFactor (meanDegreeOn G R) ≤ (alphaOn G R : ℝ)) :
    (S.card : ℝ) + (available G J S).card * shearerFactor
      (meanDegreeOn G (available G J S)) ≤ (beta G : ℝ) := by
  apply le_trans (add_le_add_right he (S.card : ℝ))
  exact_mod_cast h.score_le hs hf

end
end Erdos151
