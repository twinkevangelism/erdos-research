import problem151.Structure
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Erdos151
open Finset

/-- Degree sums on a residual with e zero edges, x crossings, and t slot edges. -/
theorem residual_density_bound {e x t L a s : ℕ}
    (density : L ≤ e + x + t) (slots : x + 2*t ≤ a*s) :
    2*L ≤ 2*e + x + a*s := by omega

/-- With k+1 selected supports, eliminate the internal edge count. C includes
the allowance for repeated crossings. No disjointness is assumed. -/
theorem aggregate_attachment_density {ι : Type*} (I : Finset ι)
    (x h L s : ι → ℕ) {e C a k : ℕ} (size : I.card = k + 1)
    (attachments : ∀ i ∈ I, h i ≤ x i)
    (density : ∀ i ∈ I, 2 * L i ≤ 2*e + x i + a * s i)
    (budget : 2*e + ∑ i ∈ I, x i ≤ C) :
    (∑ i ∈ I, 2 * L i) + k * (∑ i ∈ I, h i) ≤
      (k+1)*C + ∑ i ∈ I, a * s i := by
  have hd := sum_le_sum density
  rw [sum_add_distrib, sum_add_distrib, sum_const, smul_eq_mul, size] at hd
  have ha := Nat.mul_le_mul_left k (sum_le_sum attachments)
  have hb := Nat.mul_le_mul_left (k+1) budget
  linarith only [hd, ha, hb]

/-- Repetition correction for arbitrary integer multiplicities of individual
slots. A zero multiplicity may leave the entire incidence unused. -/
theorem crossing_repeat_budget {ι : Type*} (V : Finset ι)
    (m d cap : ι → ℕ) {e B : ℕ}
    (hd : ∀ v ∈ V, d v ≤ cap v) (hb : 2*e + ∑ v ∈ V, d v ≤ B) :
    2*e + ∑ v ∈ V, m v * d v ≤ B + ∑ v ∈ V, (m v - 1) * cap v := by
  have hh : ∀ v ∈ V, m v * d v ≤ d v + (m v - 1) * cap v := by
    intro v hv
    cases m v with
    | zero => simp
    | succ k =>
      simp only [Nat.succ_sub_one, Nat.succ_mul, Nat.add_comm (k * d v)]
      exact Nat.add_le_add_left (Nat.mul_le_mul_left k (hd v hv)) _
  have h := sum_le_sum hh
  rw [sum_add_distrib] at h
  omega

end Erdos151
