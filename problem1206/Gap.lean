module

public import problem1206.PrefixDensity

@[expose] public section

/-! A two-prefix obstruction at 51, independent of all computed certificates. -/

namespace Erdos1206

/-- Indicator for an omitted root. -/
def loss (S : Finset ℕ) (n : ℕ) : ℕ := if n ∈ S then 0 else 1

/-- A list of distinct tested vertices accounts for at most the entire loss. -/
theorem loss_budget (S : Finset ℕ) (m : ℕ) (l : List ℕ)
    (hd : l.Nodup) (hs : l.toFinset ⊆ Finset.Icc 1 m) :
    (l.map (loss S)).sum + ((S : Set ℕ) ∩ Set.Icc 1 m).ncard ≤ m := by
  rw [← List.sum_toFinset _ hd, ← Finset.coe_Icc, ← Finset.coe_inter,
    Set.ncard_coe_finset, Finset.inter_comm S]
  apply le_trans (Nat.add_le_add_right (Finset.sum_le_sum_of_subset hs) _)
  have h : ((Finset.Icc 1 m) ∩ S).card =
      ∑ i ∈ Finset.Icc 1 m, (if i ∈ S then (1 : ℕ) else 0) := by
    simp
  rw [h, ← Finset.sum_add_distrib]
  have hsum (i : ℕ) : loss S i + (if i ∈ S then 1 else 0) = 1 := by
    unfold loss
    split <;> simp
  simp [hsum, Nat.card_Icc]

/-- Every interlaced equality of distinct pairs costs an omission. -/
theorem collision_loss {S : Finset ℕ}
    (hs : IsSidon ((fun n : ℕ => n ^ 3) '' (S : Set ℕ)))
    (a b c d : ℕ) (eq : a^3 + d^3 = b^3 + c^3)
    (ne : a^3 ≠ b^3 ∧ a^3 ≠ c^3) :
    1 ≤ loss S a + loss S b + loss S c + loss S d := by
  have hn : ¬(a ∈ S ∧ b ∈ S ∧ c ∈ S ∧ d ∈ S) := by
    rintro ⟨ha, hb, hc, hd⟩
    rcases hs _ ⟨a, ha, rfl⟩ _ ⟨b, hb, rfl⟩ _ ⟨d, hd, rfl⟩ _ ⟨c, hc, rfl⟩ eq with h|h
    · exact ne.1 h.1
    · exact ne.2 h.1
  unfold loss
  split_ifs <;> first | omega | tauto

/-- Either there are at least five omissions through 36, or at least seven
through 51. The constraint uses only twelve explicitly checked collisions. -/
theorem two_prefix_obstruction (S : Finset ℕ)
    (hs : IsSidon ((fun n : ℕ => n ^ 3) '' (S : Set ℕ))) :
    ((S : Set ℕ) ∩ Set.Icc 1 36).ncard ≤ 31 ∨
    ((S : Set ℕ) ∩ Set.Icc 1 51).ncard ≤ 44 := by
  by_contra! h
  have e2 := collision_loss hs 2 9 15 16 (by decide) (by decide)
  have e6 := collision_loss hs 2 15 33 34 (by decide) (by decide)
  have e7 := collision_loss hs 9 16 33 34 (by decide) (by decide)
  have triangle : 2 ≤ loss S 2 + loss S 9 + loss S 15 + loss S 16 + loss S 33 + loss S 34 := by
    omega
  have e1 := collision_loss hs 1 9 10 12 (by decide) (by decide)
  have e3 := collision_loss hs 2 18 20 24 (by decide) (by decide)
  have e4 := collision_loss hs 10 19 24 27 (by decide) (by decide)
  have e5 := collision_loss hs 4 18 30 32 (by decide) (by decide)
  have e9 := collision_loss hs 17 26 36 39 (by decide) (by decide)
  have e10 := collision_loss hs 12 31 33 40 (by decide) (by decide)
  have e11 := collision_loss hs 4 36 40 48 (by decide) (by decide)
  have e12 := collision_loss hs 6 27 45 48 (by decide) (by decide)
  have e13 := collision_loss hs 12 38 43 51 (by decide) (by decide)
  have h36 := loss_budget S 36
    [2,9,15,16,33,34,10,19,24,27,4,18,30,32,12,36]
    (by decide) (by decide)
  have h51 := loss_budget S 51
    [2,9,15,16,33,34,10,19,24,27,4,18,30,32,12,36,39,38,43,51,40,48,45,1,6,17,20,26,31]
    (by decide) (by decide)
  simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, Nat.add_zero] at h36 h51
  -- Double each budget. Give weight 3 to the triangle and rows 4,5,
  -- weight 2 to rows 9,13, and weight 1 to rows 1,3,10,11,12.
  have slack := Nat.zero_le (loss S 1 + loss S 6 + loss S 15 + loss S 16 + loss S 19 +
    loss S 20 + loss S 30 + loss S 31 + loss S 32 + loss S 34 + loss S 36 + loss S 45)
  have a : 32 ≤ ((S : Set ℕ) ∩ Set.Icc 1 36).ncard := h.1
  have b : 45 ≤ ((S : Set ℕ) ∩ Set.Icc 1 51).ncard := h.2
  linarith only [a, b, h36, h51, triangle, e1, e3, e4, e5, e9, e10, e11, e12, e13, slack]

/-- The extra prefix test through 36 lowers the attainable threshold at 51. -/
theorem D_12_51_upper : D 12 51 ≤ 44 / 51 := by
  obtain ⟨S, _, hs, hr⟩ := (le_D_iff (M := 12) (N := 51) (by decide) (D 12 51)).mp le_rfl
  rcases two_prefix_obstruction S hs with h | h
  · refine (hr 36 (by decide) (by decide)).trans ?_
    have h' : ((((S : Set ℕ) ∩ Set.Icc 1 36).ncard) : ℚ) ≤ 31 := by exact_mod_cast h
    unfold prefixRatio
    norm_num
    linarith
  · refine (hr 51 (by decide) (by decide)).trans ?_
    have h' : ((((S : Set ℕ) ∩ Set.Icc 1 51).ncard) : ℚ) ≤ 44 := by exact_mod_cast h
    unfold prefixRatio
    norm_num
    linarith

end Erdos1206
